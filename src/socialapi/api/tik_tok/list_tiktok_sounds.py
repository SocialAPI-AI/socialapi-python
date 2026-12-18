from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.list_tiktok_sounds_date_range import ListTiktokSoundsDateRange
from ...models.tik_tok_sounds_response import TikTokSoundsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    genre: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    date_range: ListTiktokSoundsDateRange | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["genre"] = genre

    params["country_code"] = country_code

    json_date_range: str | Unset = UNSET
    if not isinstance(date_range, Unset):
        json_date_range = date_range.value

    params["date_range"] = json_date_range

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/platforms/tiktok/accounts/{account_id}/sounds".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TikTokSoundsResponse | None:
    if response.status_code == 200:
        response_200 = TikTokSoundsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | TikTokSoundsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    genre: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    date_range: ListTiktokSoundsDateRange | Unset = UNSET,
) -> Response[ErrorResponse | TikTokSoundsResponse]:
    """List popular TikTok sounds

     Lists up to 100 popular tracks from TikTok's Commercial Music Library that a post from this account
    can use, ordered by rank. To add one to a post, send a clip's sound_id as
    platform_data.tiktok.music_sound_id. Available for TikTok accounts connected through TikTok
    Business. Costs no credit.

    Args:
        account_id (str):
        genre (str | Unset):
        country_code (str | Unset):
        date_range (ListTiktokSoundsDateRange | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TikTokSoundsResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        genre=genre,
        country_code=country_code,
        date_range=date_range,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    genre: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    date_range: ListTiktokSoundsDateRange | Unset = UNSET,
) -> ErrorResponse | TikTokSoundsResponse | None:
    """List popular TikTok sounds

     Lists up to 100 popular tracks from TikTok's Commercial Music Library that a post from this account
    can use, ordered by rank. To add one to a post, send a clip's sound_id as
    platform_data.tiktok.music_sound_id. Available for TikTok accounts connected through TikTok
    Business. Costs no credit.

    Args:
        account_id (str):
        genre (str | Unset):
        country_code (str | Unset):
        date_range (ListTiktokSoundsDateRange | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TikTokSoundsResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        genre=genre,
        country_code=country_code,
        date_range=date_range,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    genre: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    date_range: ListTiktokSoundsDateRange | Unset = UNSET,
) -> Response[ErrorResponse | TikTokSoundsResponse]:
    """List popular TikTok sounds

     Lists up to 100 popular tracks from TikTok's Commercial Music Library that a post from this account
    can use, ordered by rank. To add one to a post, send a clip's sound_id as
    platform_data.tiktok.music_sound_id. Available for TikTok accounts connected through TikTok
    Business. Costs no credit.

    Args:
        account_id (str):
        genre (str | Unset):
        country_code (str | Unset):
        date_range (ListTiktokSoundsDateRange | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TikTokSoundsResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        genre=genre,
        country_code=country_code,
        date_range=date_range,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    genre: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    date_range: ListTiktokSoundsDateRange | Unset = UNSET,
) -> ErrorResponse | TikTokSoundsResponse | None:
    """List popular TikTok sounds

     Lists up to 100 popular tracks from TikTok's Commercial Music Library that a post from this account
    can use, ordered by rank. To add one to a post, send a clip's sound_id as
    platform_data.tiktok.music_sound_id. Available for TikTok accounts connected through TikTok
    Business. Costs no credit.

    Args:
        account_id (str):
        genre (str | Unset):
        country_code (str | Unset):
        date_range (ListTiktokSoundsDateRange | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TikTokSoundsResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            genre=genre,
            country_code=country_code,
            date_range=date_range,
        )
    ).parsed
