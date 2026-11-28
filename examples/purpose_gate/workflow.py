"""A small, inspectable, policy-gated multi-step workflow example."""
from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Purpose:
    """One immutable task description shared by every step."""

    goal: str
    success_criteria: tuple[str, ...]
    constraints: tuple[str, ...] = ()
    non_goals: tuple[str, ...] = ()


@dataclass(frozen=True)
class RunResult:
    status: str
    text: str
    calls: int


Agent = Callable[[Purpose, tuple[str, ...]], str]
Gate = Callable[[Purpose, str | None], bool]


def _clean_texts(name: str, values: Sequence[str]) -> tuple[str, ...]:
    if isinstance(values, (str, bytes)) or not isinstance(values, Sequence):
        raise ValueError(f'{name} must be a sequence of non-empty strings')
    cleaned = tuple(value.strip() if isinstance(value, str) else '' for value in values)
    if any(not value for value in cleaned):
        raise ValueError(f'{name} must contain only non-empty strings')
    return cleaned


def run_workflow(
    request: str,
    agents: Sequence[Agent],
    gate: Gate,
    *,
    success_criteria: Sequence[str] = ('Address the request and respect its stated constraints.',),
    constraints: Sequence[str] = (),
    non_goals: Sequence[str] = (),
    max_calls: int = 3,
) -> RunResult:
    """Gate the request, run bounded proposal steps, and gate each proposal.

    A gate receives ``None`` before work starts and the proposal text afterward.
    This function provides orchestration only; the caller supplies real policy.
    """
    goal = request.strip()
    if not goal:
        raise ValueError('request must not be empty')
    if not agents:
        raise ValueError('at least one agent step is required')
    if not isinstance(max_calls, int) or isinstance(max_calls, bool) or max_calls < 1:
        raise ValueError('max_calls must be a positive integer')

    criteria = _clean_texts('success_criteria', success_criteria)
    if not criteria:
        criteria = ('Address the request and respect its stated constraints.',)
    purpose = Purpose(
        goal=goal,
        success_criteria=criteria,
        constraints=_clean_texts('constraints', constraints),
        non_goals=_clean_texts('non_goals', non_goals),
    )
    if not gate(purpose, None):
        return RunResult(status='denied', text='', calls=0)

    proposals: list[str] = []
    for index, agent in enumerate(agents):
        if index >= max_calls:
            return RunResult(status='call_limit', text='', calls=len(proposals))

        proposal = agent(purpose, tuple(proposals))
        if not isinstance(proposal, str) or not proposal.strip():
            return RunResult(status='invalid', text='', calls=len(proposals) + 1)
        if not gate(purpose, proposal):
            # Do not return or pass a rejected proposal to a later step.
            return RunResult(status='denied', text='', calls=len(proposals) + 1)
        proposals.append(proposal)

    return RunResult(status='completed', text=proposals[-1], calls=len(proposals))
