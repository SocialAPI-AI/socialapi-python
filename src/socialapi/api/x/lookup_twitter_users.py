from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.twitter_user_lookup_response import TwitterUserLookupResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    ids: str | Unset = UNSET,
    usernames: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["ids"] = ids

    params["usernames"] = usernames

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/platforms/twitter/accounts/{account_id}/users".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TwitterUserLookupResponse | None:
    if response.status_code == 200:
        response_200 = TwitterUserLookupResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | TwitterUserLookupResponse]:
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
    ids: str | Unset = UNSET,
    usernames: str | Unset = UNSET,
) -> Response[ErrorResponse | TwitterUserLookupResponse]:
    """Look up X users

     Returns the public profiles of up to 100 X users, named by ids or by usernames. Send one of the two.
    A user X does not return is listed in not_found. X bills your X developer app $0.010 per user
    returned (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        ids (str | Unset):
        usernames (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterUserLookupResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        ids=ids,
        usernames=usernames,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    ids: str | Unset = UNSET,
    usernames: str | Unset = UNSET,
) -> ErrorResponse | TwitterUserLookupResponse | None:
    """Look up X users

     Returns the public profiles of up to 100 X users, named by ids or by usernames. Send one of the two.
    A user X does not return is listed in not_found. X bills your X developer app $0.010 per user
    returned (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        ids (str | Unset):
        usernames (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterUserLookupResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        ids=ids,
        usernames=usernames,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    ids: str | Unset = UNSET,
    usernames: str | Unset = UNSET,
) -> Response[ErrorResponse | TwitterUserLookupResponse]:
    """Look up X users

     Returns the public profiles of up to 100 X users, named by ids or by usernames. Send one of the two.
    A user X does not return is listed in not_found. X bills your X developer app $0.010 per user
    returned (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        ids (str | Unset):
        usernames (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterUserLookupResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        ids=ids,
        usernames=usernames,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    ids: str | Unset = UNSET,
    usernames: str | Unset = UNSET,
) -> ErrorResponse | TwitterUserLookupResponse | None:
    """Look up X users

     Returns the public profiles of up to 100 X users, named by ids or by usernames. Send one of the two.
    A user X does not return is listed in not_found. X bills your X developer app $0.010 per user
    returned (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        ids (str | Unset):
        usernames (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterUserLookupResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            ids=ids,
            usernames=usernames,
        )
    ).parsed
