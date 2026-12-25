from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_twitter_list_request import CreateTwitterListRequest
from ...models.error_response import ErrorResponse
from ...models.twitter_list import TwitterList
from ...types import Response


def _get_kwargs(
    account_id: str,
    *,
    body: CreateTwitterListRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/platforms/twitter/accounts/{account_id}/lists".format(
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TwitterList | None:
    if response.status_code == 201:
        response_201 = TwitterList.from_dict(response.json())

        return response_201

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
) -> Response[ErrorResponse | TwitterList]:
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
    body: CreateTwitterListRequest,
) -> Response[ErrorResponse | TwitterList]:
    """Create an X List

     Creates an X List owned by the account. Needs the lists extra permission: connect the account with
    extra_permissions: ["lists"]. X bills your X developer app $0.010 per request
    (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        body (CreateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterList]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateTwitterListRequest,
) -> ErrorResponse | TwitterList | None:
    """Create an X List

     Creates an X List owned by the account. Needs the lists extra permission: connect the account with
    extra_permissions: ["lists"]. X bills your X developer app $0.010 per request
    (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        body (CreateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterList
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateTwitterListRequest,
) -> Response[ErrorResponse | TwitterList]:
    """Create an X List

     Creates an X List owned by the account. Needs the lists extra permission: connect the account with
    extra_permissions: ["lists"]. X bills your X developer app $0.010 per request
    (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        body (CreateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterList]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateTwitterListRequest,
) -> ErrorResponse | TwitterList | None:
    """Create an X List

     Creates an X List owned by the account. Needs the lists extra permission: connect the account with
    extra_permissions: ["lists"]. X bills your X developer app $0.010 per request
    (https://docs.x.com/x-api/getting-started/pricing). No credit cost.

    Args:
        account_id (str):
        body (CreateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterList
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            body=body,
        )
    ).parsed
