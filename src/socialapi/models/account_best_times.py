from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.analytics_coverage import AnalyticsCoverage
    from ..models.overview_best_time_cell import OverviewBestTimeCell


T = TypeVar("T", bound="AccountBestTimes")


@_attrs_define
class AccountBestTimes:
    """
    Attributes:
        account_id (str):  Example: acc_01HZ9X3Q4R5M6N7P8V2K0W1J.
        cells (list[OverviewBestTimeCell]): Cells lists the hours in which something was published, by weekday then
            hour. An hour that is not listed had no post.
        coverage (AnalyticsCoverage):
        from_ (str):  Example: 2026-08-08.
        min_posts (int): MinPosts is how many posts a grid needs. Below it, cells is empty. Example: 10.
        posts_considered (int): PostsConsidered is how many posts the grid is based on. Example: 42.
        to (str):  Example: 2026-11-05.
        tz (str):  Example: Europe/Paris.
    """

    account_id: str
    cells: list[OverviewBestTimeCell]
    coverage: AnalyticsCoverage
    from_: str
    min_posts: int
    posts_considered: int
    to: str
    tz: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        cells = []
        for cells_item_data in self.cells:
            cells_item = cells_item_data.to_dict()
            cells.append(cells_item)

        coverage = self.coverage.to_dict()

        from_ = self.from_

        min_posts = self.min_posts

        posts_considered = self.posts_considered

        to = self.to

        tz = self.tz

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "cells": cells,
                "coverage": coverage,
                "from": from_,
                "min_posts": min_posts,
                "posts_considered": posts_considered,
                "to": to,
                "tz": tz,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.analytics_coverage import AnalyticsCoverage  # noqa: PLC0415
        from ..models.overview_best_time_cell import OverviewBestTimeCell  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id")

        cells = []
        _cells = d.pop("cells")
        for cells_item_data in _cells:
            cells_item = OverviewBestTimeCell.from_dict(cells_item_data)

            cells.append(cells_item)

        coverage = AnalyticsCoverage.from_dict(d.pop("coverage"))

        from_ = d.pop("from")

        min_posts = d.pop("min_posts")

        posts_considered = d.pop("posts_considered")

        to = d.pop("to")

        tz = d.pop("tz")

        account_best_times = cls(
            account_id=account_id,
            cells=cells,
            coverage=coverage,
            from_=from_,
            min_posts=min_posts,
            posts_considered=posts_considered,
            to=to,
            tz=tz,
        )

        account_best_times.additional_properties = d
        return account_best_times

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
