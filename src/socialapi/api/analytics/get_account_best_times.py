from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.best_times_response_wrapper import BestTimesResponseWrapper
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    tz: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["tz"] = tz

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/analytics/best-times".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BestTimesResponseWrapper | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BestTimesResponseWrapper.from_dict(response.json())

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
) -> Response[BestTimesResponseWrapper | ErrorResponse]:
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
    tz: str | Unset = UNSET,
) -> Response[BestTimesResponseWrapper | ErrorResponse]:
    """Get best times to post

     Returns a weekday by hour grid of how an account's posts performed, over the last 90 days or your
    plan's analytics history depth when that is shorter. Each cell is one weekday (1 is Monday, 7 is
    Sunday) and hour in tz, scored in avg_engagements by the average engagements (likes + comments +
    shares + saves) of the posts published in it. Hours without a post are not listed.
    The grid needs at least 10 posts in the range. Below that, cells is empty and posts_considered says
    how many posts there are. Weigh a cell by its posts count: an average over one post says little.
    coverage says on how many days of the range the account published, and history_cut_before is set
    when your plan's history depth moved the start of the range. For the same account, range and tz,
    best_times in GET /v1/analytics/overview returns the same grid. This route costs no credits.

    Args:
        account_id (str):
        tz (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BestTimesResponseWrapper | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        tz=tz,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    tz: str | Unset = UNSET,
) -> BestTimesResponseWrapper | ErrorResponse | None:
    """Get best times to post

     Returns a weekday by hour grid of how an account's posts performed, over the last 90 days or your
    plan's analytics history depth when that is shorter. Each cell is one weekday (1 is Monday, 7 is
    Sunday) and hour in tz, scored in avg_engagements by the average engagements (likes + comments +
    shares + saves) of the posts published in it. Hours without a post are not listed.
    The grid needs at least 10 posts in the range. Below that, cells is empty and posts_considered says
    how many posts there are. Weigh a cell by its posts count: an average over one post says little.
    coverage says on how many days of the range the account published, and history_cut_before is set
    when your plan's history depth moved the start of the range. For the same account, range and tz,
    best_times in GET /v1/analytics/overview returns the same grid. This route costs no credits.

    Args:
        account_id (str):
        tz (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BestTimesResponseWrapper | ErrorResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        tz=tz,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    tz: str | Unset = UNSET,
) -> Response[BestTimesResponseWrapper | ErrorResponse]:
    """Get best times to post

     Returns a weekday by hour grid of how an account's posts performed, over the last 90 days or your
    plan's analytics history depth when that is shorter. Each cell is one weekday (1 is Monday, 7 is
    Sunday) and hour in tz, scored in avg_engagements by the average engagements (likes + comments +
    shares + saves) of the posts published in it. Hours without a post are not listed.
    The grid needs at least 10 posts in the range. Below that, cells is empty and posts_considered says
    how many posts there are. Weigh a cell by its posts count: an average over one post says little.
    coverage says on how many days of the range the account published, and history_cut_before is set
    when your plan's history depth moved the start of the range. For the same account, range and tz,
    best_times in GET /v1/analytics/overview returns the same grid. This route costs no credits.

    Args:
        account_id (str):
        tz (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BestTimesResponseWrapper | ErrorResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        tz=tz,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    tz: str | Unset = UNSET,
) -> BestTimesResponseWrapper | ErrorResponse | None:
    """Get best times to post

     Returns a weekday by hour grid of how an account's posts performed, over the last 90 days or your
    plan's analytics history depth when that is shorter. Each cell is one weekday (1 is Monday, 7 is
    Sunday) and hour in tz, scored in avg_engagements by the average engagements (likes + comments +
    shares + saves) of the posts published in it. Hours without a post are not listed.
    The grid needs at least 10 posts in the range. Below that, cells is empty and posts_considered says
    how many posts there are. Weigh a cell by its posts count: an average over one post says little.
    coverage says on how many days of the range the account published, and history_cut_before is set
    when your plan's history depth moved the start of the range. For the same account, range and tz,
    best_times in GET /v1/analytics/overview returns the same grid. This route costs no credits.

    Args:
        account_id (str):
        tz (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BestTimesResponseWrapper | ErrorResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            tz=tz,
        )
    ).parsed
