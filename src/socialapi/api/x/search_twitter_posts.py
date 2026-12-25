import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.twitter_post_list_response import TwitterPostListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    query: str,
    archive: bool | Unset = False,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["query"] = query

    params["archive"] = archive

    json_start_time: str | Unset = UNSET
    if not isinstance(start_time, Unset):
        json_start_time = start_time.isoformat()
    params["start_time"] = json_start_time

    json_end_time: str | Unset = UNSET
    if not isinstance(end_time, Unset):
        json_end_time = end_time.isoformat()
    params["end_time"] = json_end_time

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/platforms/twitter/accounts/{account_id}/search/posts".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TwitterPostListResponse | None:
    if response.status_code == 200:
        response_200 = TwitterPostListResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | TwitterPostListResponse]:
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
    archive: bool | Unset = False,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | TwitterPostListResponse]:
    """Search X posts

     Returns the public posts that match a query, each with its author. A search covers the last 7 days.
    With archive=true it covers every public post since March 2006, and X allows one such search per
    second. A faster call gets a 429 with a Retry-After header. Set start_time to reach older posts in
    the archive. X bills your X developer app $0.005 per post returned, and can also bill $0.010 for
    each author returned with the posts (https://docs.x.com/x-api/getting-started/pricing). No credit
    cost.

    Args:
        account_id (str):
        query (str):
        archive (bool | Unset):  Default: False.
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        limit (int | Unset):  Default: 10.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterPostListResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        query=query,
        archive=archive,
        start_time=start_time,
        end_time=end_time,
        limit=limit,
        cursor=cursor,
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
    archive: bool | Unset = False,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | TwitterPostListResponse | None:
    """Search X posts

     Returns the public posts that match a query, each with its author. A search covers the last 7 days.
    With archive=true it covers every public post since March 2006, and X allows one such search per
    second. A faster call gets a 429 with a Retry-After header. Set start_time to reach older posts in
    the archive. X bills your X developer app $0.005 per post returned, and can also bill $0.010 for
    each author returned with the posts (https://docs.x.com/x-api/getting-started/pricing). No credit
    cost.

    Args:
        account_id (str):
        query (str):
        archive (bool | Unset):  Default: False.
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        limit (int | Unset):  Default: 10.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterPostListResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        query=query,
        archive=archive,
        start_time=start_time,
        end_time=end_time,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    query: str,
    archive: bool | Unset = False,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | TwitterPostListResponse]:
    """Search X posts

     Returns the public posts that match a query, each with its author. A search covers the last 7 days.
    With archive=true it covers every public post since March 2006, and X allows one such search per
    second. A faster call gets a 429 with a Retry-After header. Set start_time to reach older posts in
    the archive. X bills your X developer app $0.005 per post returned, and can also bill $0.010 for
    each author returned with the posts (https://docs.x.com/x-api/getting-started/pricing). No credit
    cost.

    Args:
        account_id (str):
        query (str):
        archive (bool | Unset):  Default: False.
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        limit (int | Unset):  Default: 10.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterPostListResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        query=query,
        archive=archive,
        start_time=start_time,
        end_time=end_time,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    query: str,
    archive: bool | Unset = False,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | TwitterPostListResponse | None:
    """Search X posts

     Returns the public posts that match a query, each with its author. A search covers the last 7 days.
    With archive=true it covers every public post since March 2006, and X allows one such search per
    second. A faster call gets a 429 with a Retry-After header. Set start_time to reach older posts in
    the archive. X bills your X developer app $0.005 per post returned, and can also bill $0.010 for
    each author returned with the posts (https://docs.x.com/x-api/getting-started/pricing). No credit
    cost.

    Args:
        account_id (str):
        query (str):
        archive (bool | Unset):  Default: False.
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        limit (int | Unset):  Default: 10.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterPostListResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            query=query,
            archive=archive,
            start_time=start_time,
            end_time=end_time,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
