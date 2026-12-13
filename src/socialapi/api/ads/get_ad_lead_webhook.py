from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ad_lead_webhook import AdLeadWebhook
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    account_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/ads/lead-webhook".format(
            account_id=quote(str(account_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdLeadWebhook | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AdLeadWebhook.from_dict(response.json())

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
) -> Response[AdLeadWebhook | ErrorResponse]:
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
) -> Response[AdLeadWebhook | ErrorResponse]:
    """Get lead webhook setup

     Returns the webhook URL and key to enter in the webhook settings of a Google Ads lead form. Each new
    lead then sends the ads.lead.created webhook for this account. Only google_ads accounts need this
    setup: on meta_ads and tiktok_ads accounts lead webhooks work as soon as the account is connected,
    and this endpoint returns resource.not_supported. Read the URL and key again after connecting the ad
    account anew. No credit cost.

    Args:
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdLeadWebhook | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
) -> AdLeadWebhook | ErrorResponse | None:
    """Get lead webhook setup

     Returns the webhook URL and key to enter in the webhook settings of a Google Ads lead form. Each new
    lead then sends the ads.lead.created webhook for this account. Only google_ads accounts need this
    setup: on meta_ads and tiktok_ads accounts lead webhooks work as soon as the account is connected,
    and this endpoint returns resource.not_supported. Read the URL and key again after connecting the ad
    account anew. No credit cost.

    Args:
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdLeadWebhook | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[AdLeadWebhook | ErrorResponse]:
    """Get lead webhook setup

     Returns the webhook URL and key to enter in the webhook settings of a Google Ads lead form. Each new
    lead then sends the ads.lead.created webhook for this account. Only google_ads accounts need this
    setup: on meta_ads and tiktok_ads accounts lead webhooks work as soon as the account is connected,
    and this endpoint returns resource.not_supported. Read the URL and key again after connecting the ad
    account anew. No credit cost.

    Args:
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdLeadWebhook | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
) -> AdLeadWebhook | ErrorResponse | None:
    """Get lead webhook setup

     Returns the webhook URL and key to enter in the webhook settings of a Google Ads lead form. Each new
    lead then sends the ads.lead.created webhook for this account. Only google_ads accounts need this
    setup: on meta_ads and tiktok_ads accounts lead webhooks work as soon as the account is connected,
    and this endpoint returns resource.not_supported. Read the URL and key again after connecting the ad
    account anew. No credit cost.

    Args:
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdLeadWebhook | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
        )
    ).parsed
