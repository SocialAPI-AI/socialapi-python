from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account import Account
from ...models.error_response import ErrorResponse
from ...models.update_account_permissions_request import UpdateAccountPermissionsRequest
from ...types import Response


def _get_kwargs(
    account_id: str,
    *,
    body: UpdateAccountPermissionsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/accounts/{account_id}".format(
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Account | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = Account.from_dict(response.json())

        return response_200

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

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Account | ErrorResponse]:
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
    body: UpdateAccountPermissionsRequest,
) -> Response[Account | ErrorResponse]:
    """Update an account's permissions or settings

     Replaces the permissions of a connected account, sets its post_series_enabled or
    realtime_events_enabled switch, or several of these at once. Send null for every permission,
    including ones added later. Removing a permission takes effect at once and immediately deletes the
    comments, messages, analytics and posts not published through SocialAPI.ai that it covers, and
    adding the permission back does not restore them. Posts published through SocialAPI.ai are kept.
    Adding a permission takes effect at once when the platform already granted it, otherwise reconnect
    the account to ask for it. Check effective_permissions in the response.
    post_series_enabled applies to X accounts only and is off by default. When on, GET
    /v1/posts/{post_id}/analytics returns daily history for the account's X posts. X bills these post
    reads to your own X app. Setting it true on another platform returns
    validation.post_series_unsupported.
    realtime_events_enabled applies to X accounts only and is off by default. When on, replies to the
    account reach your webhooks as comment.received, mentions and quotes as mention.received, reposts as
    repost.received, and direct messages as dm.received and dm.sent. X bills your own X app for them:
    $0.005 per reply, mention, quote or repost, and $0.010 per direct message received. You get the
    events the account's permissions cover: comments.read for replies, mentions, quotes and reposts,
    messages.read for direct messages.
    To turn it on, first save the Bearer Token of your X app in your X credentials, otherwise you get
    byok.bearer_token_missing. X allows 1,500 event subscriptions per X app, and each account uses up to
    6. Above that you get platform.twitter.subscription_limit. Setting it true on another platform
    returns validation.realtime_events_unsupported.
    repost.received carries ids only: the repost and the post that was reposted (platform_post_id). To
    see who reposted a post, call GET /v1/platforms/twitter/accounts/{id}/posts/{post_id}/reposted-by.

    Args:
        account_id (str):
        body (UpdateAccountPermissionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account | ErrorResponse]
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
    body: UpdateAccountPermissionsRequest,
) -> Account | ErrorResponse | None:
    """Update an account's permissions or settings

     Replaces the permissions of a connected account, sets its post_series_enabled or
    realtime_events_enabled switch, or several of these at once. Send null for every permission,
    including ones added later. Removing a permission takes effect at once and immediately deletes the
    comments, messages, analytics and posts not published through SocialAPI.ai that it covers, and
    adding the permission back does not restore them. Posts published through SocialAPI.ai are kept.
    Adding a permission takes effect at once when the platform already granted it, otherwise reconnect
    the account to ask for it. Check effective_permissions in the response.
    post_series_enabled applies to X accounts only and is off by default. When on, GET
    /v1/posts/{post_id}/analytics returns daily history for the account's X posts. X bills these post
    reads to your own X app. Setting it true on another platform returns
    validation.post_series_unsupported.
    realtime_events_enabled applies to X accounts only and is off by default. When on, replies to the
    account reach your webhooks as comment.received, mentions and quotes as mention.received, reposts as
    repost.received, and direct messages as dm.received and dm.sent. X bills your own X app for them:
    $0.005 per reply, mention, quote or repost, and $0.010 per direct message received. You get the
    events the account's permissions cover: comments.read for replies, mentions, quotes and reposts,
    messages.read for direct messages.
    To turn it on, first save the Bearer Token of your X app in your X credentials, otherwise you get
    byok.bearer_token_missing. X allows 1,500 event subscriptions per X app, and each account uses up to
    6. Above that you get platform.twitter.subscription_limit. Setting it true on another platform
    returns validation.realtime_events_unsupported.
    repost.received carries ids only: the repost and the post that was reposted (platform_post_id). To
    see who reposted a post, call GET /v1/platforms/twitter/accounts/{id}/posts/{post_id}/reposted-by.

    Args:
        account_id (str):
        body (UpdateAccountPermissionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account | ErrorResponse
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
    body: UpdateAccountPermissionsRequest,
) -> Response[Account | ErrorResponse]:
    """Update an account's permissions or settings

     Replaces the permissions of a connected account, sets its post_series_enabled or
    realtime_events_enabled switch, or several of these at once. Send null for every permission,
    including ones added later. Removing a permission takes effect at once and immediately deletes the
    comments, messages, analytics and posts not published through SocialAPI.ai that it covers, and
    adding the permission back does not restore them. Posts published through SocialAPI.ai are kept.
    Adding a permission takes effect at once when the platform already granted it, otherwise reconnect
    the account to ask for it. Check effective_permissions in the response.
    post_series_enabled applies to X accounts only and is off by default. When on, GET
    /v1/posts/{post_id}/analytics returns daily history for the account's X posts. X bills these post
    reads to your own X app. Setting it true on another platform returns
    validation.post_series_unsupported.
    realtime_events_enabled applies to X accounts only and is off by default. When on, replies to the
    account reach your webhooks as comment.received, mentions and quotes as mention.received, reposts as
    repost.received, and direct messages as dm.received and dm.sent. X bills your own X app for them:
    $0.005 per reply, mention, quote or repost, and $0.010 per direct message received. You get the
    events the account's permissions cover: comments.read for replies, mentions, quotes and reposts,
    messages.read for direct messages.
    To turn it on, first save the Bearer Token of your X app in your X credentials, otherwise you get
    byok.bearer_token_missing. X allows 1,500 event subscriptions per X app, and each account uses up to
    6. Above that you get platform.twitter.subscription_limit. Setting it true on another platform
    returns validation.realtime_events_unsupported.
    repost.received carries ids only: the repost and the post that was reposted (platform_post_id). To
    see who reposted a post, call GET /v1/platforms/twitter/accounts/{id}/posts/{post_id}/reposted-by.

    Args:
        account_id (str):
        body (UpdateAccountPermissionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account | ErrorResponse]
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
    body: UpdateAccountPermissionsRequest,
) -> Account | ErrorResponse | None:
    """Update an account's permissions or settings

     Replaces the permissions of a connected account, sets its post_series_enabled or
    realtime_events_enabled switch, or several of these at once. Send null for every permission,
    including ones added later. Removing a permission takes effect at once and immediately deletes the
    comments, messages, analytics and posts not published through SocialAPI.ai that it covers, and
    adding the permission back does not restore them. Posts published through SocialAPI.ai are kept.
    Adding a permission takes effect at once when the platform already granted it, otherwise reconnect
    the account to ask for it. Check effective_permissions in the response.
    post_series_enabled applies to X accounts only and is off by default. When on, GET
    /v1/posts/{post_id}/analytics returns daily history for the account's X posts. X bills these post
    reads to your own X app. Setting it true on another platform returns
    validation.post_series_unsupported.
    realtime_events_enabled applies to X accounts only and is off by default. When on, replies to the
    account reach your webhooks as comment.received, mentions and quotes as mention.received, reposts as
    repost.received, and direct messages as dm.received and dm.sent. X bills your own X app for them:
    $0.005 per reply, mention, quote or repost, and $0.010 per direct message received. You get the
    events the account's permissions cover: comments.read for replies, mentions, quotes and reposts,
    messages.read for direct messages.
    To turn it on, first save the Bearer Token of your X app in your X credentials, otherwise you get
    byok.bearer_token_missing. X allows 1,500 event subscriptions per X app, and each account uses up to
    6. Above that you get platform.twitter.subscription_limit. Setting it true on another platform
    returns validation.realtime_events_unsupported.
    repost.received carries ids only: the repost and the post that was reposted (platform_post_id). To
    see who reposted a post, call GET /v1/platforms/twitter/accounts/{id}/posts/{post_id}/reposted-by.

    Args:
        account_id (str):
        body (UpdateAccountPermissionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            body=body,
        )
    ).parsed
