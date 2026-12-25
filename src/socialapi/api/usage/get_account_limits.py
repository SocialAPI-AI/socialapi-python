from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.usage_limits_response import UsageLimitsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    page_id: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["page_id"] = page_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/limits".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | UsageLimitsResponse | None:
    if response.status_code == 200:
        response_200 = UsageLimitsResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | UsageLimitsResponse]:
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
    page_id: str | Unset = UNSET,
) -> Response[ErrorResponse | UsageLimitsResponse]:
    """Get account limits

     Returns a connected account's limits as a map of counts.

    On every platform you can publish to, `posts_remaining` is how many more posts SocialAPI.ai accepts
    for the account in the rolling 24 hours and `posts_total` is its 24-hour cap.
    `posts_hourly_remaining` and `posts_hourly_total` are the same for the rolling hour, and are absent
    on Pinterest, which has no hourly cap. A slot frees when the post that used it is 24 hours (or 1
    hour) old. Past a cap, a publish returns `429 publishing.velocity_limit` and a scheduled post waits
    for a free slot. YouTube uploads also count against a daily upload allowance per SocialAPI.ai
    account, which these keys do not show.

    On Facebook and Pinterest the posting caps apply to each Page or board: set `page_id` to choose one.
    Without it, Facebook reports the default Page and Pinterest returns no `posts_*` keys.

    Other keys are platform-specific: `replies_remaining` and `replies_total` on Threads, the quota
    costs and `daily_replies_remaining` on YouTube, `write_points_per_hour` and `write_points_per_day`
    on Bluesky, `quality_rating` and `messaging_tier_cap` on WhatsApp, `remain` and `total` on Zalo. An
    account with no limits returns an empty object.

    X returns the credits and post reads of your own X developer app: `credit_balance_usd_cents`,
    `credit_prepaid_usd_cents` (can be negative) and `credit_free_usd_cents` in US dollar cents, and
    `post_reads_remaining`, `post_reads_total` and `post_reads_reset_day` (day of the month) for the
    monthly post reads. The post reads need a saved Bearer Token. A key X does not return is absent.

    Args:
        account_id (str):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | UsageLimitsResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        page_id=page_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    page_id: str | Unset = UNSET,
) -> ErrorResponse | UsageLimitsResponse | None:
    """Get account limits

     Returns a connected account's limits as a map of counts.

    On every platform you can publish to, `posts_remaining` is how many more posts SocialAPI.ai accepts
    for the account in the rolling 24 hours and `posts_total` is its 24-hour cap.
    `posts_hourly_remaining` and `posts_hourly_total` are the same for the rolling hour, and are absent
    on Pinterest, which has no hourly cap. A slot frees when the post that used it is 24 hours (or 1
    hour) old. Past a cap, a publish returns `429 publishing.velocity_limit` and a scheduled post waits
    for a free slot. YouTube uploads also count against a daily upload allowance per SocialAPI.ai
    account, which these keys do not show.

    On Facebook and Pinterest the posting caps apply to each Page or board: set `page_id` to choose one.
    Without it, Facebook reports the default Page and Pinterest returns no `posts_*` keys.

    Other keys are platform-specific: `replies_remaining` and `replies_total` on Threads, the quota
    costs and `daily_replies_remaining` on YouTube, `write_points_per_hour` and `write_points_per_day`
    on Bluesky, `quality_rating` and `messaging_tier_cap` on WhatsApp, `remain` and `total` on Zalo. An
    account with no limits returns an empty object.

    X returns the credits and post reads of your own X developer app: `credit_balance_usd_cents`,
    `credit_prepaid_usd_cents` (can be negative) and `credit_free_usd_cents` in US dollar cents, and
    `post_reads_remaining`, `post_reads_total` and `post_reads_reset_day` (day of the month) for the
    monthly post reads. The post reads need a saved Bearer Token. A key X does not return is absent.

    Args:
        account_id (str):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | UsageLimitsResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        page_id=page_id,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    page_id: str | Unset = UNSET,
) -> Response[ErrorResponse | UsageLimitsResponse]:
    """Get account limits

     Returns a connected account's limits as a map of counts.

    On every platform you can publish to, `posts_remaining` is how many more posts SocialAPI.ai accepts
    for the account in the rolling 24 hours and `posts_total` is its 24-hour cap.
    `posts_hourly_remaining` and `posts_hourly_total` are the same for the rolling hour, and are absent
    on Pinterest, which has no hourly cap. A slot frees when the post that used it is 24 hours (or 1
    hour) old. Past a cap, a publish returns `429 publishing.velocity_limit` and a scheduled post waits
    for a free slot. YouTube uploads also count against a daily upload allowance per SocialAPI.ai
    account, which these keys do not show.

    On Facebook and Pinterest the posting caps apply to each Page or board: set `page_id` to choose one.
    Without it, Facebook reports the default Page and Pinterest returns no `posts_*` keys.

    Other keys are platform-specific: `replies_remaining` and `replies_total` on Threads, the quota
    costs and `daily_replies_remaining` on YouTube, `write_points_per_hour` and `write_points_per_day`
    on Bluesky, `quality_rating` and `messaging_tier_cap` on WhatsApp, `remain` and `total` on Zalo. An
    account with no limits returns an empty object.

    X returns the credits and post reads of your own X developer app: `credit_balance_usd_cents`,
    `credit_prepaid_usd_cents` (can be negative) and `credit_free_usd_cents` in US dollar cents, and
    `post_reads_remaining`, `post_reads_total` and `post_reads_reset_day` (day of the month) for the
    monthly post reads. The post reads need a saved Bearer Token. A key X does not return is absent.

    Args:
        account_id (str):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | UsageLimitsResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        page_id=page_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    page_id: str | Unset = UNSET,
) -> ErrorResponse | UsageLimitsResponse | None:
    """Get account limits

     Returns a connected account's limits as a map of counts.

    On every platform you can publish to, `posts_remaining` is how many more posts SocialAPI.ai accepts
    for the account in the rolling 24 hours and `posts_total` is its 24-hour cap.
    `posts_hourly_remaining` and `posts_hourly_total` are the same for the rolling hour, and are absent
    on Pinterest, which has no hourly cap. A slot frees when the post that used it is 24 hours (or 1
    hour) old. Past a cap, a publish returns `429 publishing.velocity_limit` and a scheduled post waits
    for a free slot. YouTube uploads also count against a daily upload allowance per SocialAPI.ai
    account, which these keys do not show.

    On Facebook and Pinterest the posting caps apply to each Page or board: set `page_id` to choose one.
    Without it, Facebook reports the default Page and Pinterest returns no `posts_*` keys.

    Other keys are platform-specific: `replies_remaining` and `replies_total` on Threads, the quota
    costs and `daily_replies_remaining` on YouTube, `write_points_per_hour` and `write_points_per_day`
    on Bluesky, `quality_rating` and `messaging_tier_cap` on WhatsApp, `remain` and `total` on Zalo. An
    account with no limits returns an empty object.

    X returns the credits and post reads of your own X developer app: `credit_balance_usd_cents`,
    `credit_prepaid_usd_cents` (can be negative) and `credit_free_usd_cents` in US dollar cents, and
    `post_reads_remaining`, `post_reads_total` and `post_reads_reset_day` (day of the month) for the
    monthly post reads. The post reads need a saved Bearer Token. A key X does not return is absent.

    Args:
        account_id (str):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | UsageLimitsResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            page_id=page_id,
        )
    ).parsed
