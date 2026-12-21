from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.platform_constraints_response import PlatformConstraintsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    platform: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["platform"] = platform

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/posts/validate",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PlatformConstraintsResponse | None:
    if response.status_code == 200:
        response_200 = PlatformConstraintsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | PlatformConstraintsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    platform: str | Unset = UNSET,
) -> Response[ErrorResponse | PlatformConstraintsResponse]:
    """Get platform constraints

     Returns media and text constraints for all supported platforms. Cacheable.
    `video_cover` says whether a video post on the platform takes, through SocialAPI.ai, a cover image
    (`cover_url`) and a cover frame (`video_cover_timestamp_ms`). TikTok accounts on the Creator path
    take a frame only, and TikTok drafts take neither.

    Args:
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PlatformConstraintsResponse]
    """

    kwargs = _get_kwargs(
        platform=platform,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    platform: str | Unset = UNSET,
) -> ErrorResponse | PlatformConstraintsResponse | None:
    """Get platform constraints

     Returns media and text constraints for all supported platforms. Cacheable.
    `video_cover` says whether a video post on the platform takes, through SocialAPI.ai, a cover image
    (`cover_url`) and a cover frame (`video_cover_timestamp_ms`). TikTok accounts on the Creator path
    take a frame only, and TikTok drafts take neither.

    Args:
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PlatformConstraintsResponse
    """

    return sync_detailed(
        client=client,
        platform=platform,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    platform: str | Unset = UNSET,
) -> Response[ErrorResponse | PlatformConstraintsResponse]:
    """Get platform constraints

     Returns media and text constraints for all supported platforms. Cacheable.
    `video_cover` says whether a video post on the platform takes, through SocialAPI.ai, a cover image
    (`cover_url`) and a cover frame (`video_cover_timestamp_ms`). TikTok accounts on the Creator path
    take a frame only, and TikTok drafts take neither.

    Args:
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PlatformConstraintsResponse]
    """

    kwargs = _get_kwargs(
        platform=platform,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    platform: str | Unset = UNSET,
) -> ErrorResponse | PlatformConstraintsResponse | None:
    """Get platform constraints

     Returns media and text constraints for all supported platforms. Cacheable.
    `video_cover` says whether a video post on the platform takes, through SocialAPI.ai, a cover image
    (`cover_url`) and a cover frame (`video_cover_timestamp_ms`). TikTok accounts on the Creator path
    take a frame only, and TikTok drafts take neither.

    Args:
        platform (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PlatformConstraintsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            platform=platform,
        )
    ).parsed
