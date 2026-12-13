from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ad_targeting_search_response import AdTargetingSearchResponse
from ...models.error_response import ErrorResponse
from ...models.search_ad_targeting_type import SearchAdTargetingType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    type_: SearchAdTargetingType,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_type_ = type_.value
    params["type"] = json_type_

    params["q"] = q

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/ads/targeting/search".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdTargetingSearchResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AdTargetingSearchResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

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
) -> Response[AdTargetingSearchResponse | ErrorResponse]:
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
    type_: SearchAdTargetingType,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[AdTargetingSearchResponse | ErrorResponse]:
    """Search targeting

     Finds targeting options by name. Put the returned ids in an ad set's or boost's targeting. No credit
    cost.

    Args:
        account_id (str):
        type_ (SearchAdTargetingType):
        q (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdTargetingSearchResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        type_=type_,
        q=q,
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
    type_: SearchAdTargetingType,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> AdTargetingSearchResponse | ErrorResponse | None:
    """Search targeting

     Finds targeting options by name. Put the returned ids in an ad set's or boost's targeting. No credit
    cost.

    Args:
        account_id (str):
        type_ (SearchAdTargetingType):
        q (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdTargetingSearchResponse | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        type_=type_,
        q=q,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    type_: SearchAdTargetingType,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[AdTargetingSearchResponse | ErrorResponse]:
    """Search targeting

     Finds targeting options by name. Put the returned ids in an ad set's or boost's targeting. No credit
    cost.

    Args:
        account_id (str):
        type_ (SearchAdTargetingType):
        q (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdTargetingSearchResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        type_=type_,
        q=q,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    type_: SearchAdTargetingType,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> AdTargetingSearchResponse | ErrorResponse | None:
    """Search targeting

     Finds targeting options by name. Put the returned ids in an ad set's or boost's targeting. No credit
    cost.

    Args:
        account_id (str):
        type_ (SearchAdTargetingType):
        q (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdTargetingSearchResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            type_=type_,
            q=q,
            limit=limit,
        )
    ).parsed
