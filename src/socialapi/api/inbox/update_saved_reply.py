from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.saved_reply import SavedReply
from ...models.update_saved_reply_params import UpdateSavedReplyParams
from ...types import Response


def _get_kwargs(
    saved_reply_id: str,
    *,
    body: UpdateSavedReplyParams,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/inbox/saved-replies/{saved_reply_id}".format(
            saved_reply_id=quote(str(saved_reply_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | SavedReply | None:
    if response.status_code == 200:
        response_200 = SavedReply.from_dict(response.json())

        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | SavedReply]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    saved_reply_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateSavedReplyParams,
) -> Response[ErrorResponse | SavedReply]:
    """Update a saved reply

     Updates the fields you send and keeps the rest. Free: no interaction credit is used.

    Args:
        saved_reply_id (str):
        body (UpdateSavedReplyParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SavedReply]
    """

    kwargs = _get_kwargs(
        saved_reply_id=saved_reply_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    saved_reply_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateSavedReplyParams,
) -> ErrorResponse | SavedReply | None:
    """Update a saved reply

     Updates the fields you send and keeps the rest. Free: no interaction credit is used.

    Args:
        saved_reply_id (str):
        body (UpdateSavedReplyParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SavedReply
    """

    return sync_detailed(
        saved_reply_id=saved_reply_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    saved_reply_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateSavedReplyParams,
) -> Response[ErrorResponse | SavedReply]:
    """Update a saved reply

     Updates the fields you send and keeps the rest. Free: no interaction credit is used.

    Args:
        saved_reply_id (str):
        body (UpdateSavedReplyParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SavedReply]
    """

    kwargs = _get_kwargs(
        saved_reply_id=saved_reply_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    saved_reply_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateSavedReplyParams,
) -> ErrorResponse | SavedReply | None:
    """Update a saved reply

     Updates the fields you send and keeps the rest. Free: no interaction credit is used.

    Args:
        saved_reply_id (str):
        body (UpdateSavedReplyParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SavedReply
    """

    return (
        await asyncio_detailed(
            saved_reply_id=saved_reply_id,
            client=client,
            body=body,
        )
    ).parsed
