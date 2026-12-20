from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ad_keywords_response import AdKeywordsResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    campaign_id: str | Unset = UNSET,
    ad_set_id: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["campaign_id"] = campaign_id

    params["ad_set_id"] = ad_set_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/ads/keywords".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdKeywordsResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AdKeywordsResponse.from_dict(response.json())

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
) -> Response[AdKeywordsResponse | ErrorResponse]:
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
    campaign_id: str | Unset = UNSET,
    ad_set_id: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[AdKeywordsResponse | ErrorResponse]:
    """List keywords

     Lists the keywords of the ad account's ad sets, then the negative keywords of its campaigns. With
    `campaign_id`, lists the keywords of that campaign's ad sets and its own negative keywords. With
    `ad_set_id`, lists the keywords and negative keywords of that ad set. For impressions, clicks and
    spend per keyword, run a query on `keyword_view` with `POST /accounts/{account_id}/ads/query`.
    `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        campaign_id (str | Unset):
        ad_set_id (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdKeywordsResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        campaign_id=campaign_id,
        ad_set_id=ad_set_id,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    campaign_id: str | Unset = UNSET,
    ad_set_id: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> AdKeywordsResponse | ErrorResponse | None:
    """List keywords

     Lists the keywords of the ad account's ad sets, then the negative keywords of its campaigns. With
    `campaign_id`, lists the keywords of that campaign's ad sets and its own negative keywords. With
    `ad_set_id`, lists the keywords and negative keywords of that ad set. For impressions, clicks and
    spend per keyword, run a query on `keyword_view` with `POST /accounts/{account_id}/ads/query`.
    `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        campaign_id (str | Unset):
        ad_set_id (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdKeywordsResponse | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        campaign_id=campaign_id,
        ad_set_id=ad_set_id,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    campaign_id: str | Unset = UNSET,
    ad_set_id: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[AdKeywordsResponse | ErrorResponse]:
    """List keywords

     Lists the keywords of the ad account's ad sets, then the negative keywords of its campaigns. With
    `campaign_id`, lists the keywords of that campaign's ad sets and its own negative keywords. With
    `ad_set_id`, lists the keywords and negative keywords of that ad set. For impressions, clicks and
    spend per keyword, run a query on `keyword_view` with `POST /accounts/{account_id}/ads/query`.
    `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        campaign_id (str | Unset):
        ad_set_id (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdKeywordsResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        campaign_id=campaign_id,
        ad_set_id=ad_set_id,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    campaign_id: str | Unset = UNSET,
    ad_set_id: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> AdKeywordsResponse | ErrorResponse | None:
    """List keywords

     Lists the keywords of the ad account's ad sets, then the negative keywords of its campaigns. With
    `campaign_id`, lists the keywords of that campaign's ad sets and its own negative keywords. With
    `ad_set_id`, lists the keywords and negative keywords of that ad set. For impressions, clicks and
    spend per keyword, run a query on `keyword_view` with `POST /accounts/{account_id}/ads/query`.
    `google_ads` accounts only. No credit cost.

    Args:
        account_id (str):
        campaign_id (str | Unset):
        ad_set_id (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdKeywordsResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            campaign_id=campaign_id,
            ad_set_id=ad_set_id,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
