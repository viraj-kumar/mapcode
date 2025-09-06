
# MIT License
# Copyright (c) 2025 Viraj Kumar
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""
mapcode.py

Provides a generic algorithm builder using the mapcode formalization.
"""

from typing import Callable, Optional

__all__ = ["algorithm"]

def algorithm(
    setup: Callable,
    update: Callable,
    answer: Optional[Callable] = None,
    bound: Optional[Callable] = None
) -> Callable:
    """Returns a mapcode algorithm. The arguments are:
    - `setup`: a function that initializes the (mutable) state.
    - `update`: a function that updates the state and returns True
    if the state can be updated further, or False if it is final.
    - `answer`: an optional function that computes the final
    answer from the final state.
    - `bound`: an optional function that computes a bound for
    the state. This bound must be non-negative and must decrease
    with each update, thereby guaranteeing termination."""
    def _algorithm(*args, **kwargs):
        state = setup(*args, **kwargs)
        current_bound = None
        if bound:
            current_bound = bound(state)
            assert current_bound >= 0, (
                f"Initialization error: State {repr(state)} has illegal bound {repr(current_bound)}. Bound must be non-negative."
            )
        while update(state):
            if bound:
                updated_bound = bound(state)
                assert updated_bound >= 0, (
                    f"Update error: State {repr(state)} has illegal bound {repr(updated_bound)}. Bound must be non-negative."
                )
                assert current_bound is not None and updated_bound < current_bound, (
                    f"Termination error: Bound for updated state {repr(state)} did not decrease: {repr(current_bound)} -> {repr(updated_bound)}."
                )
                current_bound = updated_bound
        if answer:
            return answer(state)
    return _algorithm