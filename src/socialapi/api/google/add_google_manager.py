from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_google_manager_request import AddGoogleManagerRequest
from ...models.error_response import ErrorResponse
from ...models.manager_invite import ManagerInvite
from ...types import Response


def _get_kwargs(
    account_id: str,
    *,
    body: AddGoogleManagerRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/platforms/google/accounts/{account_id}/managers".format(
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | ManagerInvite | None:
    if response.status_code == 201:
        response_201 = ManagerInvite.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | ManagerInvite]:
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
    body: AddGoogleManagerRequest,
) -> Response[ErrorResponse | ManagerInvite]:
    """Invite a manager to a Google Business Profile

     Invites a person by email, always with the role MANAGER. They get access once they accept the
    invitation. status is already_invited when Google says the person already has access or a pending
    invitation, so the call is safe to repeat. The account must be connected with the Google login of an
    owner of the profile. Otherwise the call returns 403 platform.google.owner_required.

    Args:
        account_id (str):
        body (AddGoogleManagerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ManagerInvite]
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
    body: AddGoogleManagerRequest,
) -> ErrorResponse | ManagerInvite | None:
    """Invite a manager to a Google Business Profile

     Invites a person by email, always with the role MANAGER. They get access once they accept the
    invitation. status is already_invited when Google says the person already has access or a pending
    invitation, so the call is safe to repeat. The account must be connected with the Google login of an
    owner of the profile. Otherwise the call returns 403 platform.google.owner_required.

    Args:
        account_id (str):
        body (AddGoogleManagerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ManagerInvite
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
    body: AddGoogleManagerRequest,
) -> Response[ErrorResponse | ManagerInvite]:
    """Invite a manager to a Google Business Profile

     Invites a person by email, always with the role MANAGER. They get access once they accept the
    invitation. status is already_invited when Google says the person already has access or a pending
    invitation, so the call is safe to repeat. The account must be connected with the Google login of an
    owner of the profile. Otherwise the call returns 403 platform.google.owner_required.

    Args:
        account_id (str):
        body (AddGoogleManagerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ManagerInvite]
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
    body: AddGoogleManagerRequest,
) -> ErrorResponse | ManagerInvite | None:
    """Invite a manager to a Google Business Profile

     Invites a person by email, always with the role MANAGER. They get access once they accept the
    invitation. status is already_invited when Google says the person already has access or a pending
    invitation, so the call is safe to repeat. The account must be connected with the Google login of an
    owner of the profile. Otherwise the call returns 403 platform.google.owner_required.

    Args:
        account_id (str):
        body (AddGoogleManagerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ManagerInvite
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            body=body,
        )
    ).parsed
