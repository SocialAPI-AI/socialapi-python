from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ad_assets_response import AdAssetsResponse
from ...models.error_response import ErrorResponse
from ...models.list_ad_assets_type import ListAdAssetsType
from ...types import UNSET, Response


def _get_kwargs(
    account_id: str,
    *,
    type_: ListAdAssetsType,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_type_ = type_.value
    params["type"] = json_type_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/ads/assets".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdAssetsResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AdAssetsResponse.from_dict(response.json())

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
) -> Response[AdAssetsResponse | ErrorResponse]:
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
    type_: ListAdAssetsType,
) -> Response[AdAssetsResponse | ErrorResponse]:
    """List ad assets

     Lists what an ad, a boost or a conversion on this ad account can name by id: Facebook Pages,
    Instagram accounts, datasets and pixels, TikTok identities, Google conversion actions, or the
    business that owns the ad account. Pass the returned `id` to the other ads endpoints as
    `options.page_id`, `options.instagram_user_id`, `options.identity_id` (with `subtype` as
    `options.identity_type`), or as `destination_id` when you send conversions. For a `BC_AUTH_TT`
    identity, also send `raw.identity_authorized_bc_id` as `options.identity_authorized_bc_id`. On
    `tiktok_ads`, the `id` of a dataset is for `destination_id`; for `options.pixel_id` of an ad set,
    send `raw.pixel_id`. `meta_ads` accounts have `page`, `instagram_account`, `dataset` and `business`.
    `tiktok_ads` accounts have `identity` and `dataset`. `google_ads` accounts have `conversion_action`.
    A type the platform does not have answers 501. The list is not paged. No credit cost.

    Args:
        account_id (str):
        type_ (ListAdAssetsType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdAssetsResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        type_=type_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    type_: ListAdAssetsType,
) -> AdAssetsResponse | ErrorResponse | None:
    """List ad assets

     Lists what an ad, a boost or a conversion on this ad account can name by id: Facebook Pages,
    Instagram accounts, datasets and pixels, TikTok identities, Google conversion actions, or the
    business that owns the ad account. Pass the returned `id` to the other ads endpoints as
    `options.page_id`, `options.instagram_user_id`, `options.identity_id` (with `subtype` as
    `options.identity_type`), or as `destination_id` when you send conversions. For a `BC_AUTH_TT`
    identity, also send `raw.identity_authorized_bc_id` as `options.identity_authorized_bc_id`. On
    `tiktok_ads`, the `id` of a dataset is for `destination_id`; for `options.pixel_id` of an ad set,
    send `raw.pixel_id`. `meta_ads` accounts have `page`, `instagram_account`, `dataset` and `business`.
    `tiktok_ads` accounts have `identity` and `dataset`. `google_ads` accounts have `conversion_action`.
    A type the platform does not have answers 501. The list is not paged. No credit cost.

    Args:
        account_id (str):
        type_ (ListAdAssetsType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdAssetsResponse | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        type_=type_,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    type_: ListAdAssetsType,
) -> Response[AdAssetsResponse | ErrorResponse]:
    """List ad assets

     Lists what an ad, a boost or a conversion on this ad account can name by id: Facebook Pages,
    Instagram accounts, datasets and pixels, TikTok identities, Google conversion actions, or the
    business that owns the ad account. Pass the returned `id` to the other ads endpoints as
    `options.page_id`, `options.instagram_user_id`, `options.identity_id` (with `subtype` as
    `options.identity_type`), or as `destination_id` when you send conversions. For a `BC_AUTH_TT`
    identity, also send `raw.identity_authorized_bc_id` as `options.identity_authorized_bc_id`. On
    `tiktok_ads`, the `id` of a dataset is for `destination_id`; for `options.pixel_id` of an ad set,
    send `raw.pixel_id`. `meta_ads` accounts have `page`, `instagram_account`, `dataset` and `business`.
    `tiktok_ads` accounts have `identity` and `dataset`. `google_ads` accounts have `conversion_action`.
    A type the platform does not have answers 501. The list is not paged. No credit cost.

    Args:
        account_id (str):
        type_ (ListAdAssetsType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdAssetsResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        type_=type_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    type_: ListAdAssetsType,
) -> AdAssetsResponse | ErrorResponse | None:
    """List ad assets

     Lists what an ad, a boost or a conversion on this ad account can name by id: Facebook Pages,
    Instagram accounts, datasets and pixels, TikTok identities, Google conversion actions, or the
    business that owns the ad account. Pass the returned `id` to the other ads endpoints as
    `options.page_id`, `options.instagram_user_id`, `options.identity_id` (with `subtype` as
    `options.identity_type`), or as `destination_id` when you send conversions. For a `BC_AUTH_TT`
    identity, also send `raw.identity_authorized_bc_id` as `options.identity_authorized_bc_id`. On
    `tiktok_ads`, the `id` of a dataset is for `destination_id`; for `options.pixel_id` of an ad set,
    send `raw.pixel_id`. `meta_ads` accounts have `page`, `instagram_account`, `dataset` and `business`.
    `tiktok_ads` accounts have `identity` and `dataset`. `google_ads` accounts have `conversion_action`.
    A type the platform does not have answers 501. The list is not paged. No credit cost.

    Args:
        account_id (str):
        type_ (ListAdAssetsType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdAssetsResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            type_=type_,
        )
    ).parsed
