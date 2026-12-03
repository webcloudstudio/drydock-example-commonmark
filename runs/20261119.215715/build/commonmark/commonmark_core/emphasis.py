"""Emphasis delimiters: flanking rules, the delimiter stack and the "process emphasis" procedure.

The appendix of the specification gives the procedure. :class:`DelimiterStack` is a doubly linked
list of :class:`Delimiter` entries, ordered from the start of the input (``bottom``) to the end
(``top``). :func:`process_emphasis` pairs closers with openers in that stack and rewrites a flat
list of inline nodes: the nodes between an opener and its closer become the children of a new
``emph`` or ``strong`` node.

This module does not know the inline node class. The caller passes a ``wrap(kind, children)``
callable that builds the emphasis node, so the inline parser stays the owner of node types.
"""

from __future__ import annotations

import unicodedata
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from commonmark_core.escapes import ASCII_PUNCTUATION

EMPHASIS_CHARS = frozenset("*_")
_WHITESPACE_CHARS = frozenset(" \t\n\f\r")

Wrap = Callable[[str, list[Any]], Any]


@dataclass(eq=False)
class Delimiter:
    """One run of ``*`` or ``_`` on the delimiter stack.

    ``node`` is the text node holding the run; ``original`` is the run length as written and
    ``count`` the number of characters still unused. ``prev`` points toward the start of the
    input and ``next`` toward the end.

    Bracket openers share the stack: ``char`` is ``[`` and ``image`` marks ``![``. ``active`` is
    cleared on ``[`` openers once a link has formed around them, so links never nest.
    """

    char: str
    node: Any
    original: int
    count: int
    can_open: bool
    can_close: bool
    prev: Delimiter | None = None
    next: Delimiter | None = None
    active: bool = True
    image: bool = False


class DelimiterStack:
    """Doubly linked list of delimiters, from the start of the input (``bottom``) to ``top``."""

    def __init__(self) -> None:
        self.bottom: Delimiter | None = None
        self.top: Delimiter | None = None

    def push(self, entry: Delimiter) -> Delimiter:
        """Append ``entry`` at the top of the stack and return it."""
        entry.prev = self.top
        entry.next = None
        if self.top is not None:
            self.top.next = entry
        else:
            self.bottom = entry
        self.top = entry
        return entry

    def remove(self, entry: Delimiter) -> None:
        """Unlink ``entry``. Its own pointers are left in place so a walk can step past it."""
        if entry.prev is not None:
            entry.prev.next = entry.next
        else:
            self.bottom = entry.next
        if entry.next is not None:
            entry.next.prev = entry.prev
        else:
            self.top = entry.prev

    def __iter__(self):
        entry = self.bottom
        while entry is not None:
            yield entry
            entry = entry.next


def _is_whitespace(char: str | None) -> bool:
    """Unicode whitespace for flanking: the start and end of the text count as whitespace."""
    return char is None or char in _WHITESPACE_CHARS or unicodedata.category(char) == "Zs"


def _is_punctuation(char: str | None) -> bool:
    """Unicode punctuation for flanking: categories P and S, plus ASCII punctuation."""
    if char is None:
        return False
    return char in ASCII_PUNCTUATION or unicodedata.category(char)[0] in "PS"


def delimiter_flags(char: str, before: str | None, after: str | None) -> tuple[bool, bool]:
    """Return ``(can_open, can_close)`` for a run of ``char`` with neighbours ``before``/``after``.

    ``before`` and ``after`` are the characters immediately outside the run; None stands for the
    start or end of the text.
    """
    before_ws = _is_whitespace(before)
    after_ws = _is_whitespace(after)
    before_punct = _is_punctuation(before)
    after_punct = _is_punctuation(after)

    left_flanking = not after_ws and (not after_punct or before_ws or before_punct)
    right_flanking = not before_ws and (not before_punct or after_ws or after_punct)

    if char == "*":
        return left_flanking, right_flanking
    # Underscore may not open or close emphasis inside a word.
    can_open = left_flanking and (not right_flanking or before_punct)
    can_close = right_flanking and (not left_flanking or after_punct)
    return can_open, can_close


def _rule_of_three_allows(opener: Delimiter, closer: Delimiter) -> bool:
    """The multiple-of-3 rule, as stated in the appendix's valid-opener condition."""
    if not (closer.can_open or opener.can_close):
        return True
    if closer.original % 3 == 0:
        return True
    return (opener.original + closer.original) % 3 != 0


def _find_opener(closer: Delimiter, stack_bottom: Delimiter | None, bound: Delimiter | None) -> Delimiter | None:
    """Look back from ``closer`` for a valid opener above ``stack_bottom`` and ``bound``."""
    opener = closer.prev
    while opener is not None and opener is not stack_bottom and opener is not bound:
        if opener.char == closer.char and opener.can_open and _rule_of_three_allows(opener, closer):
            return opener
        opener = opener.prev
    return None


def _index_of(nodes: list[Any], target: Any) -> int:
    for index, node in enumerate(nodes):
        if node is target:
            return index
    raise ValueError("delimiter node is not in the inline list")


def _drop(stack: DelimiterStack, nodes: list[Any], entry: Delimiter) -> None:
    """Remove an emptied delimiter from the stack and its text node from the inline list."""
    stack.remove(entry)
    del nodes[_index_of(nodes, entry.node)]


def process_emphasis(
    stack: DelimiterStack,
    nodes: list[Any],
    stack_bottom: Delimiter | None,
    wrap: Wrap,
) -> None:
    """Run the appendix "process emphasis" procedure above ``stack_bottom``.

    ``stack_bottom`` is None to process the whole stack. Otherwise only delimiters above it are
    considered, and it is left on the stack. Matched spans are built with ``wrap(kind, children)``
    where ``kind`` is ``"emph"`` or ``"strong"``; ``nodes`` is updated in place. Afterwards every
    delimiter above ``stack_bottom`` is removed from the stack; its text stays in ``nodes``.
    """
    # Per delimiter type, closer length modulo 3, and whether the closer can also open: the
    # element before the last closer that found no opener. Initially the stack bottom.
    openers_bottom: dict[tuple[str, int, bool], Delimiter | None] = {}

    closer = stack.bottom if stack_bottom is None else stack_bottom.next
    while closer is not None:
        if closer.char not in EMPHASIS_CHARS or not closer.can_close:
            closer = closer.next
            continue

        key = (closer.char, closer.original % 3, closer.can_open)
        bound = openers_bottom.get(key, stack_bottom)
        opener = _find_opener(closer, stack_bottom, bound)

        if opener is not None:
            use = 2 if opener.count >= 2 and closer.count >= 2 else 1
            kind = "strong" if use == 2 else "emph"

            # Delimiters strictly between opener and closer leave the stack; their text stays.
            between = opener.next
            while between is not None and between is not closer:
                following = between.next
                stack.remove(between)
                between = following

            opener_index = _index_of(nodes, opener.node)
            closer_index = _index_of(nodes, closer.node)
            nodes[opener_index + 1 : closer_index] = [
                wrap(kind, nodes[opener_index + 1 : closer_index])
            ]

            opener.count -= use
            closer.count -= use
            opener.node.text = opener.char * opener.count
            closer.node.text = closer.char * closer.count

            if opener.count == 0:
                _drop(stack, nodes, opener)
            if closer.count == 0:
                following = closer.next
                _drop(stack, nodes, closer)
                closer = following
            # Otherwise the same closer, now shorter, looks for another opener.
            continue

        openers_bottom[key] = closer.prev
        following = closer.next
        if not closer.can_open:
            stack.remove(closer)
        closer = following

    # Everything above stack_bottom leaves the stack; leftover characters stay as text.
    while stack.top is not None and stack.top is not stack_bottom:
        stack.remove(stack.top)
