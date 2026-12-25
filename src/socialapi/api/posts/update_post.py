from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.update_post_request import UpdatePostRequest
from ...models.update_post_response import UpdatePostResponse
from ...types import Response


def _get_kwargs(
    post_id: str,
    *,
    body: UpdatePostRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/posts/{post_id}".format(
            post_id=quote(str(post_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | UpdatePostResponse | None:
    if response.status_code == 200:
        response_200 = UpdatePostResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | UpdatePostResponse]:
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
    body: UpdatePostRequest,
) -> Response[ErrorResponse | UpdatePostResponse]:
    """Update a post

     Updates the text, media, schedule time, targets, or hidden status of a pending post.
    Posts in `draft`, `scheduled`, or `failed` status accept every field. Updating a failed post does
    not republish it: call `POST /posts/{post_id}/retry` afterwards.
    A `published` or `partial` post accepts `text`, plus `platform_data.google.callToAction` when it is
    live on Google Business Profile. Any other field returns `400 validation.field_not_editable`.
    The new text is applied in place on Google Business Profile and on Facebook Page text, photo and
    album posts, keeping their likes and comments. Instagram does not allow editing a caption after
    publishing, and Facebook videos, Reels and stories cannot be edited either: those targets keep their
    published text, and their accounts are listed in `not_updated_account_ids`. A post live only on such
    targets returns `409 post.state_invalid`.
    On X, an edit creates a new version of the post with its own ID. `platform_post_id` and `permalink`
    change, the SocialAPI.ai post ID stays the same, and the earlier X IDs still find the post. X allows
    5 edits in the 30 minutes after publishing, and only on accounts with a paid X subscription. A post
    with a poll, a post in a Community and a reply to someone else's post cannot be edited. X bills each
    edit to your X app as a new post.
    X also bills one profile read ($0.010) when the account is not yet known to have a paid X
    subscription. A post live only on X, on an account without one, returns `403
    platform.twitter.subscription_required`.
    The media of an X post is attached again to the new version, so the files must still be available.
    `platform.twitter.edit_not_sent` means this took too long and the post is unchanged: send the edit
    again. After `platform.twitter.edit_unconfirmed`, check the post on X first, because the edit may be
    live.
    When only some live targets accept the edit, the response is the error from the first one that
    refused, and `error.meta` lists `updated_account_ids` and `not_updated_account_ids`. Send the same
    request again to finish the edit.
    `queue_id` moves the post to another Queue, and `queue_id: null` takes it out of its Queue and keeps
    its time.
    Omit `targets` to keep the current ones. Sending `targets` replaces them all.
    `scheduled_at` must be in the future, and a scheduled post must keep at least one target.

    Args:
        post_id (str):
        body (UpdatePostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | UpdatePostResponse]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePostRequest,
) -> ErrorResponse | UpdatePostResponse | None:
    """Update a post

     Updates the text, media, schedule time, targets, or hidden status of a pending post.
    Posts in `draft`, `scheduled`, or `failed` status accept every field. Updating a failed post does
    not republish it: call `POST /posts/{post_id}/retry` afterwards.
    A `published` or `partial` post accepts `text`, plus `platform_data.google.callToAction` when it is
    live on Google Business Profile. Any other field returns `400 validation.field_not_editable`.
    The new text is applied in place on Google Business Profile and on Facebook Page text, photo and
    album posts, keeping their likes and comments. Instagram does not allow editing a caption after
    publishing, and Facebook videos, Reels and stories cannot be edited either: those targets keep their
    published text, and their accounts are listed in `not_updated_account_ids`. A post live only on such
    targets returns `409 post.state_invalid`.
    On X, an edit creates a new version of the post with its own ID. `platform_post_id` and `permalink`
    change, the SocialAPI.ai post ID stays the same, and the earlier X IDs still find the post. X allows
    5 edits in the 30 minutes after publishing, and only on accounts with a paid X subscription. A post
    with a poll, a post in a Community and a reply to someone else's post cannot be edited. X bills each
    edit to your X app as a new post.
    X also bills one profile read ($0.010) when the account is not yet known to have a paid X
    subscription. A post live only on X, on an account without one, returns `403
    platform.twitter.subscription_required`.
    The media of an X post is attached again to the new version, so the files must still be available.
    `platform.twitter.edit_not_sent` means this took too long and the post is unchanged: send the edit
    again. After `platform.twitter.edit_unconfirmed`, check the post on X first, because the edit may be
    live.
    When only some live targets accept the edit, the response is the error from the first one that
    refused, and `error.meta` lists `updated_account_ids` and `not_updated_account_ids`. Send the same
    request again to finish the edit.
    `queue_id` moves the post to another Queue, and `queue_id: null` takes it out of its Queue and keeps
    its time.
    Omit `targets` to keep the current ones. Sending `targets` replaces them all.
    `scheduled_at` must be in the future, and a scheduled post must keep at least one target.

    Args:
        post_id (str):
        body (UpdatePostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | UpdatePostResponse
    """

    return sync_detailed(
        post_id=post_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    post_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePostRequest,
) -> Response[ErrorResponse | UpdatePostResponse]:
    """Update a post

     Updates the text, media, schedule time, targets, or hidden status of a pending post.
    Posts in `draft`, `scheduled`, or `failed` status accept every field. Updating a failed post does
    not republish it: call `POST /posts/{post_id}/retry` afterwards.
    A `published` or `partial` post accepts `text`, plus `platform_data.google.callToAction` when it is
    live on Google Business Profile. Any other field returns `400 validation.field_not_editable`.
    The new text is applied in place on Google Business Profile and on Facebook Page text, photo and
    album posts, keeping their likes and comments. Instagram does not allow editing a caption after
    publishing, and Facebook videos, Reels and stories cannot be edited either: those targets keep their
    published text, and their accounts are listed in `not_updated_account_ids`. A post live only on such
    targets returns `409 post.state_invalid`.
    On X, an edit creates a new version of the post with its own ID. `platform_post_id` and `permalink`
    change, the SocialAPI.ai post ID stays the same, and the earlier X IDs still find the post. X allows
    5 edits in the 30 minutes after publishing, and only on accounts with a paid X subscription. A post
    with a poll, a post in a Community and a reply to someone else's post cannot be edited. X bills each
    edit to your X app as a new post.
    X also bills one profile read ($0.010) when the account is not yet known to have a paid X
    subscription. A post live only on X, on an account without one, returns `403
    platform.twitter.subscription_required`.
    The media of an X post is attached again to the new version, so the files must still be available.
    `platform.twitter.edit_not_sent` means this took too long and the post is unchanged: send the edit
    again. After `platform.twitter.edit_unconfirmed`, check the post on X first, because the edit may be
    live.
    When only some live targets accept the edit, the response is the error from the first one that
    refused, and `error.meta` lists `updated_account_ids` and `not_updated_account_ids`. Send the same
    request again to finish the edit.
    `queue_id` moves the post to another Queue, and `queue_id: null` takes it out of its Queue and keeps
    its time.
    Omit `targets` to keep the current ones. Sending `targets` replaces them all.
    `scheduled_at` must be in the future, and a scheduled post must keep at least one target.

    Args:
        post_id (str):
        body (UpdatePostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | UpdatePostResponse]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePostRequest,
) -> ErrorResponse | UpdatePostResponse | None:
    """Update a post

     Updates the text, media, schedule time, targets, or hidden status of a pending post.
    Posts in `draft`, `scheduled`, or `failed` status accept every field. Updating a failed post does
    not republish it: call `POST /posts/{post_id}/retry` afterwards.
    A `published` or `partial` post accepts `text`, plus `platform_data.google.callToAction` when it is
    live on Google Business Profile. Any other field returns `400 validation.field_not_editable`.
    The new text is applied in place on Google Business Profile and on Facebook Page text, photo and
    album posts, keeping their likes and comments. Instagram does not allow editing a caption after
    publishing, and Facebook videos, Reels and stories cannot be edited either: those targets keep their
    published text, and their accounts are listed in `not_updated_account_ids`. A post live only on such
    targets returns `409 post.state_invalid`.
    On X, an edit creates a new version of the post with its own ID. `platform_post_id` and `permalink`
    change, the SocialAPI.ai post ID stays the same, and the earlier X IDs still find the post. X allows
    5 edits in the 30 minutes after publishing, and only on accounts with a paid X subscription. A post
    with a poll, a post in a Community and a reply to someone else's post cannot be edited. X bills each
    edit to your X app as a new post.
    X also bills one profile read ($0.010) when the account is not yet known to have a paid X
    subscription. A post live only on X, on an account without one, returns `403
    platform.twitter.subscription_required`.
    The media of an X post is attached again to the new version, so the files must still be available.
    `platform.twitter.edit_not_sent` means this took too long and the post is unchanged: send the edit
    again. After `platform.twitter.edit_unconfirmed`, check the post on X first, because the edit may be
    live.
    When only some live targets accept the edit, the response is the error from the first one that
    refused, and `error.meta` lists `updated_account_ids` and `not_updated_account_ids`. Send the same
    request again to finish the edit.
    `queue_id` moves the post to another Queue, and `queue_id: null` takes it out of its Queue and keeps
    its time.
    Omit `targets` to keep the current ones. Sending `targets` replaces them all.
    `scheduled_at` must be in the future, and a scheduled post must keep at least one target.

    Args:
        post_id (str):
        body (UpdatePostRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | UpdatePostResponse
    """

    return (
        await asyncio_detailed(
            post_id=post_id,
            client=client,
            body=body,
        )
    ).parsed
