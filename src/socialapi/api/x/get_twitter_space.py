from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.twitter_space import TwitterSpace
from ...types import Response


def _get_kwargs(
    account_id: str,
    space_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/platforms/twitter/accounts/{account_id}/spaces/{space_id}".format(
            account_id=quote(str(account_id), safe=""),
            space_id=quote(str(space_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TwitterSpace | None:
    if response.status_code == 200:
        response_200 = TwitterSpace.from_dict(response.json())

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
) -> Response[ErrorResponse | TwitterSpace]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    space_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | TwitterSpace]:
    """Get an X Space

     Returns a live or scheduled X Space with its creator. X does not return a Space that has ended.
    Needs the spaces extra permission: connect the account with extra_permissions: ["spaces"]. X bills
    your X developer app $0.005 per Space returned, and can also bill $0.010 for the user returned as
    its creator (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        space_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterSpace]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        space_id=space_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    space_id: str,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | TwitterSpace | None:
    """Get an X Space

     Returns a live or scheduled X Space with its creator. X does not return a Space that has ended.
    Needs the spaces extra permission: connect the account with extra_permissions: ["spaces"]. X bills
    your X developer app $0.005 per Space returned, and can also bill $0.010 for the user returned as
    its creator (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        space_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterSpace
    """

    return sync_detailed(
        account_id=account_id,
        space_id=space_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    space_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | TwitterSpace]:
    """Get an X Space

     Returns a live or scheduled X Space with its creator. X does not return a Space that has ended.
    Needs the spaces extra permission: connect the account with extra_permissions: ["spaces"]. X bills
    your X developer app $0.005 per Space returned, and can also bill $0.010 for the user returned as
    its creator (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        space_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterSpace]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        space_id=space_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    space_id: str,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | TwitterSpace | None:
    """Get an X Space

     Returns a live or scheduled X Space with its creator. X does not return a Space that has ended.
    Needs the spaces extra permission: connect the account with extra_permissions: ["spaces"]. X bills
    your X developer app $0.005 per Space returned, and can also bill $0.010 for the user returned as
    its creator (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        space_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterSpace
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            space_id=space_id,
            client=client,
        )
    ).parsed
