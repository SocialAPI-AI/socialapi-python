from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.twitter_article_draft import TwitterArticleDraft
from ...models.twitter_article_response import TwitterArticleResponse
from ...types import Response


def _get_kwargs(
    account_id: str,
    *,
    body: TwitterArticleDraft,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/platforms/twitter/accounts/{account_id}/articles".format(
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TwitterArticleResponse | None:
    if response.status_code == 201:
        response_201 = TwitterArticleResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | TwitterArticleResponse]:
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
    body: TwitterArticleDraft,
) -> Response[ErrorResponse | TwitterArticleResponse]:
    """Create an X Article draft

     Creates a draft of an X Article, a long post with a title, headings, lists and quotes. Publish it
    with POST /platforms/twitter/accounts/{account_id}/articles/{article_id}/publish. For plain text,
    send one block of type unstyled per paragraph. Articles need a paid X subscription on the account,
    and X allows 10 Article requests per account per 24 hours. X bills your X developer app, and its
    pricing page does not name the price of an Article (https://docs.x.com/x-api/getting-
    started/pricing). No credit cost.

    Args:
        account_id (str):
        body (TwitterArticleDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterArticleResponse]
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
    body: TwitterArticleDraft,
) -> ErrorResponse | TwitterArticleResponse | None:
    """Create an X Article draft

     Creates a draft of an X Article, a long post with a title, headings, lists and quotes. Publish it
    with POST /platforms/twitter/accounts/{account_id}/articles/{article_id}/publish. For plain text,
    send one block of type unstyled per paragraph. Articles need a paid X subscription on the account,
    and X allows 10 Article requests per account per 24 hours. X bills your X developer app, and its
    pricing page does not name the price of an Article (https://docs.x.com/x-api/getting-
    started/pricing). No credit cost.

    Args:
        account_id (str):
        body (TwitterArticleDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterArticleResponse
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
    body: TwitterArticleDraft,
) -> Response[ErrorResponse | TwitterArticleResponse]:
    """Create an X Article draft

     Creates a draft of an X Article, a long post with a title, headings, lists and quotes. Publish it
    with POST /platforms/twitter/accounts/{account_id}/articles/{article_id}/publish. For plain text,
    send one block of type unstyled per paragraph. Articles need a paid X subscription on the account,
    and X allows 10 Article requests per account per 24 hours. X bills your X developer app, and its
    pricing page does not name the price of an Article (https://docs.x.com/x-api/getting-
    started/pricing). No credit cost.

    Args:
        account_id (str):
        body (TwitterArticleDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TwitterArticleResponse]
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
    body: TwitterArticleDraft,
) -> ErrorResponse | TwitterArticleResponse | None:
    """Create an X Article draft

     Creates a draft of an X Article, a long post with a title, headings, lists and quotes. Publish it
    with POST /platforms/twitter/accounts/{account_id}/articles/{article_id}/publish. For plain text,
    send one block of type unstyled per paragraph. Articles need a paid X subscription on the account,
    and X allows 10 Article requests per account per 24 hours. X bills your X developer app, and its
    pricing page does not name the price of an Article (https://docs.x.com/x-api/getting-
    started/pricing). No credit cost.

    Args:
        account_id (str):
        body (TwitterArticleDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TwitterArticleResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            body=body,
        )
    ).parsed
