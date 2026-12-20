from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ad_keyword import AdKeyword
from ...models.ad_keyword_update import AdKeywordUpdate
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    account_id: str,
    keyword_id: str,
    *,
    body: AdKeywordUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/accounts/{account_id}/ads/keywords/{keyword_id}".format(
            account_id=quote(str(account_id), safe=""),
            keyword_id=quote(str(keyword_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdKeyword | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AdKeyword.from_dict(response.json())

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
) -> Response[AdKeyword | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    keyword_id: str,
    *,
    client: AuthenticatedClient,
    body: AdKeywordUpdate,
) -> Response[AdKeyword | ErrorResponse]:
    """Update keyword

     Pauses or resumes a keyword, or changes its bid. Fields you leave out stay as they are. To change
    the text or the match type, delete the keyword and add a new one. A negative keyword cannot be
    updated and answers 400. `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        keyword_id (str):
        body (AdKeywordUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdKeyword | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        keyword_id=keyword_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    keyword_id: str,
    *,
    client: AuthenticatedClient,
    body: AdKeywordUpdate,
) -> AdKeyword | ErrorResponse | None:
    """Update keyword

     Pauses or resumes a keyword, or changes its bid. Fields you leave out stay as they are. To change
    the text or the match type, delete the keyword and add a new one. A negative keyword cannot be
    updated and answers 400. `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        keyword_id (str):
        body (AdKeywordUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdKeyword | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        keyword_id=keyword_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    keyword_id: str,
    *,
    client: AuthenticatedClient,
    body: AdKeywordUpdate,
) -> Response[AdKeyword | ErrorResponse]:
    """Update keyword

     Pauses or resumes a keyword, or changes its bid. Fields you leave out stay as they are. To change
    the text or the match type, delete the keyword and add a new one. A negative keyword cannot be
    updated and answers 400. `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        keyword_id (str):
        body (AdKeywordUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdKeyword | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        keyword_id=keyword_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    keyword_id: str,
    *,
    client: AuthenticatedClient,
    body: AdKeywordUpdate,
) -> AdKeyword | ErrorResponse | None:
    """Update keyword

     Pauses or resumes a keyword, or changes its bid. Fields you leave out stay as they are. To change
    the text or the match type, delete the keyword and add a new one. A negative keyword cannot be
    updated and answers 400. `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        keyword_id (str):
        body (AdKeywordUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdKeyword | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            keyword_id=keyword_id,
            client=client,
            body=body,
        )
    ).parsed
