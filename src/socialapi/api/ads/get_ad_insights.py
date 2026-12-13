from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ad_insights_response import AdInsightsResponse
from ...models.error_response import ErrorResponse
from ...models.get_ad_insights_granularity import GetAdInsightsGranularity
from ...models.get_ad_insights_level import GetAdInsightsLevel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    level: GetAdInsightsLevel | Unset = UNSET,
    object_ids: str | Unset = UNSET,
    since: str,
    until: str,
    granularity: GetAdInsightsGranularity | Unset = UNSET,
    metrics: str | Unset = UNSET,
    breakdowns: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_level: str | Unset = UNSET
    if not isinstance(level, Unset):
        json_level = level.value

    params["level"] = json_level

    params["object_ids"] = object_ids

    params["since"] = since

    params["until"] = until

    json_granularity: str | Unset = UNSET
    if not isinstance(granularity, Unset):
        json_granularity = granularity.value

    params["granularity"] = json_granularity

    params["metrics"] = metrics

    params["breakdowns"] = breakdowns

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/ads/insights".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdInsightsResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AdInsightsResponse.from_dict(response.json())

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
) -> Response[AdInsightsResponse | ErrorResponse]:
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
    level: GetAdInsightsLevel | Unset = UNSET,
    object_ids: str | Unset = UNSET,
    since: str,
    until: str,
    granularity: GetAdInsightsGranularity | Unset = UNSET,
    metrics: str | Unset = UNSET,
    breakdowns: str | Unset = UNSET,
) -> Response[AdInsightsResponse | ErrorResponse]:
    """Get ad insights

     Reports performance for the account or for its campaigns, ad sets or ads between two dates in the ad
    account time zone. Money is in the account currency. No credit cost.

    Args:
        account_id (str):
        level (GetAdInsightsLevel | Unset):
        object_ids (str | Unset):
        since (str):
        until (str):
        granularity (GetAdInsightsGranularity | Unset):
        metrics (str | Unset):
        breakdowns (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdInsightsResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        level=level,
        object_ids=object_ids,
        since=since,
        until=until,
        granularity=granularity,
        metrics=metrics,
        breakdowns=breakdowns,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    level: GetAdInsightsLevel | Unset = UNSET,
    object_ids: str | Unset = UNSET,
    since: str,
    until: str,
    granularity: GetAdInsightsGranularity | Unset = UNSET,
    metrics: str | Unset = UNSET,
    breakdowns: str | Unset = UNSET,
) -> AdInsightsResponse | ErrorResponse | None:
    """Get ad insights

     Reports performance for the account or for its campaigns, ad sets or ads between two dates in the ad
    account time zone. Money is in the account currency. No credit cost.

    Args:
        account_id (str):
        level (GetAdInsightsLevel | Unset):
        object_ids (str | Unset):
        since (str):
        until (str):
        granularity (GetAdInsightsGranularity | Unset):
        metrics (str | Unset):
        breakdowns (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdInsightsResponse | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        level=level,
        object_ids=object_ids,
        since=since,
        until=until,
        granularity=granularity,
        metrics=metrics,
        breakdowns=breakdowns,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    level: GetAdInsightsLevel | Unset = UNSET,
    object_ids: str | Unset = UNSET,
    since: str,
    until: str,
    granularity: GetAdInsightsGranularity | Unset = UNSET,
    metrics: str | Unset = UNSET,
    breakdowns: str | Unset = UNSET,
) -> Response[AdInsightsResponse | ErrorResponse]:
    """Get ad insights

     Reports performance for the account or for its campaigns, ad sets or ads between two dates in the ad
    account time zone. Money is in the account currency. No credit cost.

    Args:
        account_id (str):
        level (GetAdInsightsLevel | Unset):
        object_ids (str | Unset):
        since (str):
        until (str):
        granularity (GetAdInsightsGranularity | Unset):
        metrics (str | Unset):
        breakdowns (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdInsightsResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        level=level,
        object_ids=object_ids,
        since=since,
        until=until,
        granularity=granularity,
        metrics=metrics,
        breakdowns=breakdowns,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    level: GetAdInsightsLevel | Unset = UNSET,
    object_ids: str | Unset = UNSET,
    since: str,
    until: str,
    granularity: GetAdInsightsGranularity | Unset = UNSET,
    metrics: str | Unset = UNSET,
    breakdowns: str | Unset = UNSET,
) -> AdInsightsResponse | ErrorResponse | None:
    """Get ad insights

     Reports performance for the account or for its campaigns, ad sets or ads between two dates in the ad
    account time zone. Money is in the account currency. No credit cost.

    Args:
        account_id (str):
        level (GetAdInsightsLevel | Unset):
        object_ids (str | Unset):
        since (str):
        until (str):
        granularity (GetAdInsightsGranularity | Unset):
        metrics (str | Unset):
        breakdowns (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdInsightsResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            level=level,
            object_ids=object_ids,
            since=since,
            until=until,
            granularity=granularity,
            metrics=metrics,
            breakdowns=breakdowns,
        )
    ).parsed
