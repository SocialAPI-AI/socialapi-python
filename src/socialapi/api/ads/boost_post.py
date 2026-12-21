from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ad_boost_request import AdBoostRequest
from ...models.ad_boost_result import AdBoostResult
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    account_id: str,
    *,
    body: AdBoostRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_id}/ads/boosts".format(
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdBoostResult | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = AdBoostResult.from_dict(response.json())

        return response_201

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
) -> Response[AdBoostResult | ErrorResponse]:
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
    body: AdBoostRequest,
) -> Response[AdBoostResult | ErrorResponse]:
    """Boost post

     Promotes an existing post: creates its campaign, ad set and ad and returns their ids. Boosts
    Facebook and Instagram posts through a meta_ads account and TikTok posts through a tiktok_ads
    account. Send post_id for a post published through SocialAPI.ai, or platform_post_id. A budget is
    required. The boost is created paused unless status is active. No credit cost.

    Args:
        account_id (str):
        body (AdBoostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdBoostResult | ErrorResponse]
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
    body: AdBoostRequest,
) -> AdBoostResult | ErrorResponse | None:
    """Boost post

     Promotes an existing post: creates its campaign, ad set and ad and returns their ids. Boosts
    Facebook and Instagram posts through a meta_ads account and TikTok posts through a tiktok_ads
    account. Send post_id for a post published through SocialAPI.ai, or platform_post_id. A budget is
    required. The boost is created paused unless status is active. No credit cost.

    Args:
        account_id (str):
        body (AdBoostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdBoostResult | ErrorResponse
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
    body: AdBoostRequest,
) -> Response[AdBoostResult | ErrorResponse]:
    """Boost post

     Promotes an existing post: creates its campaign, ad set and ad and returns their ids. Boosts
    Facebook and Instagram posts through a meta_ads account and TikTok posts through a tiktok_ads
    account. Send post_id for a post published through SocialAPI.ai, or platform_post_id. A budget is
    required. The boost is created paused unless status is active. No credit cost.

    Args:
        account_id (str):
        body (AdBoostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdBoostResult | ErrorResponse]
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
    body: AdBoostRequest,
) -> AdBoostResult | ErrorResponse | None:
    """Boost post

     Promotes an existing post: creates its campaign, ad set and ad and returns their ids. Boosts
    Facebook and Instagram posts through a meta_ads account and TikTok posts through a tiktok_ads
    account. Send post_id for a post published through SocialAPI.ai, or platform_post_id. A budget is
    required. The boost is created paused unless status is active. No credit cost.

    Args:
        account_id (str):
        body (AdBoostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdBoostResult | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            body=body,
        )
    ).parsed
