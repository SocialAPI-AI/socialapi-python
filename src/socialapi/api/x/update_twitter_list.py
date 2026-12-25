from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.success_response import SuccessResponse
from ...models.update_twitter_list_request import UpdateTwitterListRequest
from ...types import Response


def _get_kwargs(
    account_id: str,
    list_id: str,
    *,
    body: UpdateTwitterListRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/platforms/twitter/accounts/{account_id}/lists/{list_id}".format(
            account_id=quote(str(account_id), safe=""),
            list_id=quote(str(list_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | SuccessResponse | None:
    if response.status_code == 200:
        response_200 = SuccessResponse.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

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
) -> Response[ErrorResponse | SuccessResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    list_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTwitterListRequest,
) -> Response[ErrorResponse | SuccessResponse]:
    """Update an X List

     Changes the name, description or visibility of an X List the account owns. Send at least one field.
    Needs the lists extra permission: connect the account with extra_permissions: ["lists"]. X bills
    your X developer app $0.005 per request (https://docs.x.com/x-api/getting-started/pricing). No
    credit cost.

    Args:
        account_id (str):
        list_id (str):
        body (UpdateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SuccessResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        list_id=list_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    list_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTwitterListRequest,
) -> ErrorResponse | SuccessResponse | None:
    """Update an X List

     Changes the name, description or visibility of an X List the account owns. Send at least one field.
    Needs the lists extra permission: connect the account with extra_permissions: ["lists"]. X bills
    your X developer app $0.005 per request (https://docs.x.com/x-api/getting-started/pricing). No
    credit cost.

    Args:
        account_id (str):
        list_id (str):
        body (UpdateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SuccessResponse
    """

    return sync_detailed(
        account_id=account_id,
        list_id=list_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    list_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTwitterListRequest,
) -> Response[ErrorResponse | SuccessResponse]:
    """Update an X List

     Changes the name, description or visibility of an X List the account owns. Send at least one field.
    Needs the lists extra permission: connect the account with extra_permissions: ["lists"]. X bills
    your X developer app $0.005 per request (https://docs.x.com/x-api/getting-started/pricing). No
    credit cost.

    Args:
        account_id (str):
        list_id (str):
        body (UpdateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SuccessResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        list_id=list_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    list_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTwitterListRequest,
) -> ErrorResponse | SuccessResponse | None:
    """Update an X List

     Changes the name, description or visibility of an X List the account owns. Send at least one field.
    Needs the lists extra permission: connect the account with extra_permissions: ["lists"]. X bills
    your X developer app $0.005 per request (https://docs.x.com/x-api/getting-started/pricing). No
    credit cost.

    Args:
        account_id (str):
        list_id (str):
        body (UpdateTwitterListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SuccessResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            list_id=list_id,
            client=client,
            body=body,
        )
    ).parsed
