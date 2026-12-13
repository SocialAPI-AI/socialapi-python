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
    post_id: str,
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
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

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/posts/{post_id}/analytics".format(
            post_id=quote(str(post_id), safe=""),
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
    post_id: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
) -> Response[AnalyticsResponseWrapper | ErrorResponse]:
    """Get post analytics history

     Returns daily history for a published post: how its figures grew, one point per day. This is the
    history route. For the post's current figures, use GET /v1/posts/{post_id}/metrics instead.
    post_likes, post_comments and post_shares are present on every platform that publishes them.
    Platforms with post insights add their own metric names, for example instagram_post_reach,
    instagram_post_saved, instagram_story_reach, post_media_view and post_clicks (Facebook),
    threads_post_views, linkedin_post_impression_count and tiktok_post_video_views. These are running
    totals: the difference between two days is what was added between them. On a YouTube video,
    youtube_views and youtube_estimated_minutes_watched are counts per day.
    A post has one point per day for its first 30 days after publishing; after that its last point is
    its final figure. An older post may have no earlier points. On X, a post has daily history only when
    its account has post_series_enabled on (see PATCH /v1/accounts/{account_id}).
    Breakdown metrics, such as reactions by type, carry a dimension on each point; filter one value with
    dimension. Where a breakdown has partition true its values add up, and each day also has one point
    without a dimension holding their total; never add up the values of a breakdown with partition
    false. A breakdown with partition false appears only when a single target of the post holds it,
    since values from several audiences do not add up. coverage says how many post targets and days the
    response covers, and history_cut_before is set when your plan's history depth moved the start of the
    range.

    Args:
        post_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsResponseWrapper | ErrorResponse]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        from_=from_,
        to=to,
        metrics=metrics,
        metric=metric,
        dimension=dimension,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post_id: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
) -> AnalyticsResponseWrapper | ErrorResponse | None:
    """Get post analytics history

     Returns daily history for a published post: how its figures grew, one point per day. This is the
    history route. For the post's current figures, use GET /v1/posts/{post_id}/metrics instead.
    post_likes, post_comments and post_shares are present on every platform that publishes them.
    Platforms with post insights add their own metric names, for example instagram_post_reach,
    instagram_post_saved, instagram_story_reach, post_media_view and post_clicks (Facebook),
    threads_post_views, linkedin_post_impression_count and tiktok_post_video_views. These are running
    totals: the difference between two days is what was added between them. On a YouTube video,
    youtube_views and youtube_estimated_minutes_watched are counts per day.
    A post has one point per day for its first 30 days after publishing; after that its last point is
    its final figure. An older post may have no earlier points. On X, a post has daily history only when
    its account has post_series_enabled on (see PATCH /v1/accounts/{account_id}).
    Breakdown metrics, such as reactions by type, carry a dimension on each point; filter one value with
    dimension. Where a breakdown has partition true its values add up, and each day also has one point
    without a dimension holding their total; never add up the values of a breakdown with partition
    false. A breakdown with partition false appears only when a single target of the post holds it,
    since values from several audiences do not add up. coverage says how many post targets and days the
    response covers, and history_cut_before is set when your plan's history depth moved the start of the
    range.

    Args:
        post_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsResponseWrapper | ErrorResponse
    """

    return sync_detailed(
        post_id=post_id,
        client=client,
        from_=from_,
        to=to,
        metrics=metrics,
        metric=metric,
        dimension=dimension,
    ).parsed


async def asyncio_detailed(
    post_id: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
) -> Response[AnalyticsResponseWrapper | ErrorResponse]:
    """Get post analytics history

     Returns daily history for a published post: how its figures grew, one point per day. This is the
    history route. For the post's current figures, use GET /v1/posts/{post_id}/metrics instead.
    post_likes, post_comments and post_shares are present on every platform that publishes them.
    Platforms with post insights add their own metric names, for example instagram_post_reach,
    instagram_post_saved, instagram_story_reach, post_media_view and post_clicks (Facebook),
    threads_post_views, linkedin_post_impression_count and tiktok_post_video_views. These are running
    totals: the difference between two days is what was added between them. On a YouTube video,
    youtube_views and youtube_estimated_minutes_watched are counts per day.
    A post has one point per day for its first 30 days after publishing; after that its last point is
    its final figure. An older post may have no earlier points. On X, a post has daily history only when
    its account has post_series_enabled on (see PATCH /v1/accounts/{account_id}).
    Breakdown metrics, such as reactions by type, carry a dimension on each point; filter one value with
    dimension. Where a breakdown has partition true its values add up, and each day also has one point
    without a dimension holding their total; never add up the values of a breakdown with partition
    false. A breakdown with partition false appears only when a single target of the post holds it,
    since values from several audiences do not add up. coverage says how many post targets and days the
    response covers, and history_cut_before is set when your plan's history depth moved the start of the
    range.

    Args:
        post_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsResponseWrapper | ErrorResponse]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        from_=from_,
        to=to,
        metrics=metrics,
        metric=metric,
        dimension=dimension,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post_id: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    metrics: str | Unset = UNSET,
    metric: list[str] | Unset = UNSET,
    dimension: str | Unset = UNSET,
) -> AnalyticsResponseWrapper | ErrorResponse | None:
    """Get post analytics history

     Returns daily history for a published post: how its figures grew, one point per day. This is the
    history route. For the post's current figures, use GET /v1/posts/{post_id}/metrics instead.
    post_likes, post_comments and post_shares are present on every platform that publishes them.
    Platforms with post insights add their own metric names, for example instagram_post_reach,
    instagram_post_saved, instagram_story_reach, post_media_view and post_clicks (Facebook),
    threads_post_views, linkedin_post_impression_count and tiktok_post_video_views. These are running
    totals: the difference between two days is what was added between them. On a YouTube video,
    youtube_views and youtube_estimated_minutes_watched are counts per day.
    A post has one point per day for its first 30 days after publishing; after that its last point is
    its final figure. An older post may have no earlier points. On X, a post has daily history only when
    its account has post_series_enabled on (see PATCH /v1/accounts/{account_id}).
    Breakdown metrics, such as reactions by type, carry a dimension on each point; filter one value with
    dimension. Where a breakdown has partition true its values add up, and each day also has one point
    without a dimension holding their total; never add up the values of a breakdown with partition
    false. A breakdown with partition false appears only when a single target of the post holds it,
    since values from several audiences do not add up. coverage says how many post targets and days the
    response covers, and history_cut_before is set when your plan's history depth moved the start of the
    range.

    Args:
        post_id (str):
        from_ (str | Unset):
        to (str | Unset):
        metrics (str | Unset):
        metric (list[str] | Unset):
        dimension (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsResponseWrapper | ErrorResponse
    """

    return (
        await asyncio_detailed(
            post_id=post_id,
            client=client,
            from_=from_,
            to=to,
            metrics=metrics,
            metric=metric,
            dimension=dimension,
        )
    ).parsed
