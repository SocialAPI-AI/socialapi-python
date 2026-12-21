from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_response_wrapper import AnalyticsResponseWrapper
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
    page_id: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["metrics"] = metrics

    json_metric: list[str] | Unset = UNSET
    if not isinstance(metric, Unset):
        json_metric = metric

    params["metric"] = json_metric

    params["dimension"] = dimension

    params["page_id"] = page_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/analytics".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AnalyticsResponseWrapper | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AnalyticsResponseWrapper.from_dict(response.json())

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
) -> Response[AnalyticsResponseWrapper | ErrorResponse]:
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
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
    page_id: str | Unset = UNSET,
) -> Response[AnalyticsResponseWrapper | ErrorResponse]:
    """Get account analytics history

     Returns daily history for a connected account: followers, the platform's own insights, audience
    demographics, inbox metrics, and the daily counts of the replies, private replies, DMs, review and
    mention replies, and comment moderation SocialAPI.ai performed. An account with none of these in the
    range returns an empty series.
    Follower history covers Instagram, Facebook Pages, Threads, TikTok, YouTube, LinkedIn, Bluesky and
    Zalo, one point per day, under followers_count (TikTok, Bluesky, Zalo), instagram_followers_count,
    threads_followers_count, linkedin_follower_count, subscriber_count (YouTube) and page_follows
    (Facebook Pages). following_count is the number of accounts the account follows, on Instagram,
    TikTok and Bluesky. A day without a reading has no point: days_spanned on the next point says how
    many days its change covers.
    Daily insights keep each platform's metric names, for example instagram_reach, instagram_views,
    page_media_view, page_post_engagements, threads_views, linkedin_page_views, youtube_views,
    tiktok_video_views, and CALL_CLICKS on Google Business Profile. An insight the account's permissions
    or its platform do not provide has no series: reconnect the account to grant a missing permission.
    Audience demographics have one reading per week, for example instagram_follower_demographics_country
    (also _city, _age and _gender), threads_follower_demographics_country, page_follows_country,
    linkedin_follower_counts_by_industry, youtube_viewer_percentage_age_group and
    tiktok_audience_countries.
    Inbox metrics are inbound_messages and inbound_comments, counted per day, and
    first_response_median_seconds, the median time to the first reply.
    Values are whole numbers. Percentages and ratios are in hundredths of a percent (7554 is 75.54%).
    Watch times are in milliseconds, except on YouTube: youtube_estimated_minutes_watched is in minutes
    and youtube_average_view_duration in seconds.
    Each series names its metric kind (gauge for a level you may diff, flow for a per-day count you may
    sum) and the timezone its days were cut on. Every point also carries how many subjects contributed
    to that day, always present and always at least 1, even for a single-subject account.
    Breakdown metrics, such as an audience by country, carry a dimension on each point; filter one value
    with dimension. Where a breakdown has partition true its values add up, and each day also has one
    point without a dimension holding their total; never add up the values of a breakdown with partition
    false. coverage says how many subjects (the account and its pages) and days the response covers, and
    history_cut_before is set when your plan's history depth moved the start of the range.

    Args:
        account_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsResponseWrapper | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        from_=from_,
        to=to,
        metrics=metrics,
        metric=metric,
        dimension=dimension,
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
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
    page_id: str | Unset = UNSET,
) -> AnalyticsResponseWrapper | ErrorResponse | None:
    """Get account analytics history

     Returns daily history for a connected account: followers, the platform's own insights, audience
    demographics, inbox metrics, and the daily counts of the replies, private replies, DMs, review and
    mention replies, and comment moderation SocialAPI.ai performed. An account with none of these in the
    range returns an empty series.
    Follower history covers Instagram, Facebook Pages, Threads, TikTok, YouTube, LinkedIn, Bluesky and
    Zalo, one point per day, under followers_count (TikTok, Bluesky, Zalo), instagram_followers_count,
    threads_followers_count, linkedin_follower_count, subscriber_count (YouTube) and page_follows
    (Facebook Pages). following_count is the number of accounts the account follows, on Instagram,
    TikTok and Bluesky. A day without a reading has no point: days_spanned on the next point says how
    many days its change covers.
    Daily insights keep each platform's metric names, for example instagram_reach, instagram_views,
    page_media_view, page_post_engagements, threads_views, linkedin_page_views, youtube_views,
    tiktok_video_views, and CALL_CLICKS on Google Business Profile. An insight the account's permissions
    or its platform do not provide has no series: reconnect the account to grant a missing permission.
    Audience demographics have one reading per week, for example instagram_follower_demographics_country
    (also _city, _age and _gender), threads_follower_demographics_country, page_follows_country,
    linkedin_follower_counts_by_industry, youtube_viewer_percentage_age_group and
    tiktok_audience_countries.
    Inbox metrics are inbound_messages and inbound_comments, counted per day, and
    first_response_median_seconds, the median time to the first reply.
    Values are whole numbers. Percentages and ratios are in hundredths of a percent (7554 is 75.54%).
    Watch times are in milliseconds, except on YouTube: youtube_estimated_minutes_watched is in minutes
    and youtube_average_view_duration in seconds.
    Each series names its metric kind (gauge for a level you may diff, flow for a per-day count you may
    sum) and the timezone its days were cut on. Every point also carries how many subjects contributed
    to that day, always present and always at least 1, even for a single-subject account.
    Breakdown metrics, such as an audience by country, carry a dimension on each point; filter one value
    with dimension. Where a breakdown has partition true its values add up, and each day also has one
    point without a dimension holding their total; never add up the values of a breakdown with partition
    false. coverage says how many subjects (the account and its pages) and days the response covers, and
    history_cut_before is set when your plan's history depth moved the start of the range.

    Args:
        account_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsResponseWrapper | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        from_=from_,
        to=to,
        metrics=metrics,
        metric=metric,
        dimension=dimension,
        page_id=page_id,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
    page_id: str | Unset = UNSET,
) -> Response[AnalyticsResponseWrapper | ErrorResponse]:
    """Get account analytics history

     Returns daily history for a connected account: followers, the platform's own insights, audience
    demographics, inbox metrics, and the daily counts of the replies, private replies, DMs, review and
    mention replies, and comment moderation SocialAPI.ai performed. An account with none of these in the
    range returns an empty series.
    Follower history covers Instagram, Facebook Pages, Threads, TikTok, YouTube, LinkedIn, Bluesky and
    Zalo, one point per day, under followers_count (TikTok, Bluesky, Zalo), instagram_followers_count,
    threads_followers_count, linkedin_follower_count, subscriber_count (YouTube) and page_follows
    (Facebook Pages). following_count is the number of accounts the account follows, on Instagram,
    TikTok and Bluesky. A day without a reading has no point: days_spanned on the next point says how
    many days its change covers.
    Daily insights keep each platform's metric names, for example instagram_reach, instagram_views,
    page_media_view, page_post_engagements, threads_views, linkedin_page_views, youtube_views,
    tiktok_video_views, and CALL_CLICKS on Google Business Profile. An insight the account's permissions
    or its platform do not provide has no series: reconnect the account to grant a missing permission.
    Audience demographics have one reading per week, for example instagram_follower_demographics_country
    (also _city, _age and _gender), threads_follower_demographics_country, page_follows_country,
    linkedin_follower_counts_by_industry, youtube_viewer_percentage_age_group and
    tiktok_audience_countries.
    Inbox metrics are inbound_messages and inbound_comments, counted per day, and
    first_response_median_seconds, the median time to the first reply.
    Values are whole numbers. Percentages and ratios are in hundredths of a percent (7554 is 75.54%).
    Watch times are in milliseconds, except on YouTube: youtube_estimated_minutes_watched is in minutes
    and youtube_average_view_duration in seconds.
    Each series names its metric kind (gauge for a level you may diff, flow for a per-day count you may
    sum) and the timezone its days were cut on. Every point also carries how many subjects contributed
    to that day, always present and always at least 1, even for a single-subject account.
    Breakdown metrics, such as an audience by country, carry a dimension on each point; filter one value
    with dimension. Where a breakdown has partition true its values add up, and each day also has one
    point without a dimension holding their total; never add up the values of a breakdown with partition
    false. coverage says how many subjects (the account and its pages) and days the response covers, and
    history_cut_before is set when your plan's history depth moved the start of the range.

    Args:
        account_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsResponseWrapper | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        from_=from_,
        to=to,
        metrics=metrics,
        metric=metric,
        dimension=dimension,
        page_id=page_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
    page_id: str | Unset = UNSET,
) -> AnalyticsResponseWrapper | ErrorResponse | None:
    """Get account analytics history

     Returns daily history for a connected account: followers, the platform's own insights, audience
    demographics, inbox metrics, and the daily counts of the replies, private replies, DMs, review and
    mention replies, and comment moderation SocialAPI.ai performed. An account with none of these in the
    range returns an empty series.
    Follower history covers Instagram, Facebook Pages, Threads, TikTok, YouTube, LinkedIn, Bluesky and
    Zalo, one point per day, under followers_count (TikTok, Bluesky, Zalo), instagram_followers_count,
    threads_followers_count, linkedin_follower_count, subscriber_count (YouTube) and page_follows
    (Facebook Pages). following_count is the number of accounts the account follows, on Instagram,
    TikTok and Bluesky. A day without a reading has no point: days_spanned on the next point says how
    many days its change covers.
    Daily insights keep each platform's metric names, for example instagram_reach, instagram_views,
    page_media_view, page_post_engagements, threads_views, linkedin_page_views, youtube_views,
    tiktok_video_views, and CALL_CLICKS on Google Business Profile. An insight the account's permissions
    or its platform do not provide has no series: reconnect the account to grant a missing permission.
    Audience demographics have one reading per week, for example instagram_follower_demographics_country
    (also _city, _age and _gender), threads_follower_demographics_country, page_follows_country,
    linkedin_follower_counts_by_industry, youtube_viewer_percentage_age_group and
    tiktok_audience_countries.
    Inbox metrics are inbound_messages and inbound_comments, counted per day, and
    first_response_median_seconds, the median time to the first reply.
    Values are whole numbers. Percentages and ratios are in hundredths of a percent (7554 is 75.54%).
    Watch times are in milliseconds, except on YouTube: youtube_estimated_minutes_watched is in minutes
    and youtube_average_view_duration in seconds.
    Each series names its metric kind (gauge for a level you may diff, flow for a per-day count you may
    sum) and the timezone its days were cut on. Every point also carries how many subjects contributed
    to that day, always present and always at least 1, even for a single-subject account.
    Breakdown metrics, such as an audience by country, carry a dimension on each point; filter one value
    with dimension. Where a breakdown has partition true its values add up, and each day also has one
    point without a dimension holding their total; never add up the values of a breakdown with partition
    false. coverage says how many subjects (the account and its pages) and days the response covers, and
    history_cut_before is set when your plan's history depth moved the start of the range.

    Args:
        account_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):
        page_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsResponseWrapper | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            from_=from_,
            to=to,
            metrics=metrics,
            metric=metric,
            dimension=dimension,
            page_id=page_id,
        )
    ).parsed
