from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.twitter_news_list_response import TwitterNewsListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    query: str,
    max_age_hours: int | Unset = 168,
    limit: int | Unset = 10,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["query"] = query

    params["max_age_hours"] = max_age_hours

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/platforms/twitter/accounts/{account_id}/search/news".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TwitterNewsListResponse | None:
    if response.status_code == 200:
        response_200 = TwitterNewsListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | TwitterNewsListResponse]:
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
    query: str,
    max_age_hours: int | Unset = 168,
    limit: int | Unset = 10,
) -> Response[ErrorResponse | TwitterNewsListResponse]:
    """Search X news

     Returns the news stories that match a query. X writes each story from posts, listed in post_ids. X
    returns one page only. X bills your X developer app, and its pricing page does not name the price of
    a news search (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        query (str):
        max_age_hours (int | Unset):  Default: 168.
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterNewsListResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        query=query,
        max_age_hours=max_age_hours,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    query: str,
    max_age_hours: int | Unset = 168,
    limit: int | Unset = 10,
) -> ErrorResponse | TwitterNewsListResponse | None:
    """Search X news

     Returns the news stories that match a query. X writes each story from posts, listed in post_ids. X
    returns one page only. X bills your X developer app, and its pricing page does not name the price of
    a news search (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        query (str):
        max_age_hours (int | Unset):  Default: 168.
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterNewsListResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        query=query,
        max_age_hours=max_age_hours,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    query: str,
    max_age_hours: int | Unset = 168,
    limit: int | Unset = 10,
) -> Response[ErrorResponse | TwitterNewsListResponse]:
    """Search X news

     Returns the news stories that match a query. X writes each story from posts, listed in post_ids. X
    returns one page only. X bills your X developer app, and its pricing page does not name the price of
    a news search (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        query (str):
        max_age_hours (int | Unset):  Default: 168.
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterNewsListResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        query=query,
        max_age_hours=max_age_hours,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    query: str,
    max_age_hours: int | Unset = 168,
    limit: int | Unset = 10,
) -> ErrorResponse | TwitterNewsListResponse | None:
    """Search X news

     Returns the news stories that match a query. X writes each story from posts, listed in post_ids. X
    returns one page only. X bills your X developer app, and its pricing page does not name the price of
    a news search (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        query (str):
        max_age_hours (int | Unset):  Default: 168.
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterNewsListResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            query=query,
            max_age_hours=max_age_hours,
            limit=limit,
        )
    ).parsed
