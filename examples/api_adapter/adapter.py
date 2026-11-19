"""Dependency-free request normalization and bounded asynchronous-job polling."""
from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any


class AdapterError(ValueError):
    pass


@dataclass(frozen=True)
class JobRequest:
    model: str
    prompt: str
    max_tokens: int
    temperature: float


@dataclass(frozen=True)
class Completion:
    job_id: str
    model: str
    text: str


def normalize_request(payload: Mapping[str, Any], *, max_prompt_chars: int = 8_000) -> JobRequest:
    """Validate a chat-like payload and map it into a provider-neutral job."""
    if not isinstance(payload, Mapping):
        raise AdapterError('request must be a mapping')
    if not isinstance(max_prompt_chars, int) or max_prompt_chars < 1:
        raise AdapterError('max_prompt_chars must be a positive integer')

    model = payload.get('model')
    messages = payload.get('messages')
    if not isinstance(model, str) or not model.strip():
        raise AdapterError('model must be a non-empty string')
    if not isinstance(messages, list) or not messages:
        raise AdapterError('messages must be a non-empty list')
    if len(messages) > 100:
        raise AdapterError('too many messages')

    prompt_parts: list[str] = []
    for message in messages:
        if not isinstance(message, Mapping):
            raise AdapterError('each message must be a mapping')
        role = message.get('role')
        content = message.get('content')
        if role not in {'system', 'user', 'assistant'}:
            raise AdapterError('message role is not supported')
        if not isinstance(content, str) or not content.strip():
            raise AdapterError('message content must be a non-empty string')
        prompt_parts.append(f'{role.capitalize()}: {content.strip()}')

    prompt = '\n'.join(prompt_parts)
    if len(prompt) > max_prompt_chars:
        raise AdapterError('prompt exceeds the configured size limit')

    max_tokens = payload.get('max_tokens', 256)
    temperature = payload.get('temperature', 0.7)
    if not isinstance(max_tokens, int) or isinstance(max_tokens, bool) or not 1 <= max_tokens <= 8_192:
        raise AdapterError('max_tokens must be an integer between 1 and 8192')
    if not isinstance(temperature, (int, float)) or isinstance(temperature, bool) or not 0 <= temperature <= 2:
        raise AdapterError('temperature must be between 0 and 2')

    return JobRequest(
        model=model.strip(),
        prompt=prompt,
        max_tokens=max_tokens,
        temperature=float(temperature),
    )


def run_bounded_job(
    job: JobRequest,
    submit: Callable[[JobRequest], str],
    poll: Callable[[str], Mapping[str, Any]],
    *,
    max_polls: int = 5,
) -> Completion:
    """Submit once and poll a finite number of times using injected provider I/O."""
    if not isinstance(max_polls, int) or max_polls < 1:
        raise ValueError('max_polls must be a positive integer')
    job_id = submit(job)
    if not isinstance(job_id, str) or not job_id.strip():
        raise AdapterError('provider returned an invalid job identifier')

    for _ in range(max_polls):
        status = poll(job_id)
        if not isinstance(status, Mapping):
            raise AdapterError('provider returned an invalid status')
        if status.get('error'):
            raise AdapterError('provider reported a job failure')
        if status.get('done'):
            text = status.get('text')
            if not isinstance(text, str):
                raise AdapterError('completed job did not contain text')
            return Completion(job_id=job_id, model=job.model, text=text)
    raise TimeoutError(f'job did not complete after {max_polls} polls')
