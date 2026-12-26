from dataclasses import dataclass
from datetime import date



@dataclass(frozen=True)
class Sale:
    order_id: str
    order_date: date
    year: int
    month: str                 # "2026-03"
    customer_id: str | None    # some sales have no customer
    segment: str               # "Unknown" when the customer is unknown
    store_id: str
    region: str                # "Unknown" when the store is unknown
    product_id: str
    product_name: str
    category: str
    channel: str
    quantity: int              # negative for a return
    unit_price: float
    unit_cost: float
    discount: float            # 0.15 means 15%
    revenue: float
    profit: float



@dataclass(frozen=True)
class YearSummary:
    year: int
    revenue: float
    profit: float
    orders: int
    margin_percent: float | None
    target: float | None
    revenue_last_year: float | None    # the same months of the year before
    target_percent: float | None
    status: str                        # "Met" or "Missed"
    growth_percent: float | None


@dataclass(frozen=True)
class RegionSummary:
    year: int
    region: str
    revenue: float
    profit: float
    orders: int
    margin_percent: float | None
    target: float | None
    revenue_last_year: float | None
    target_percent: float | None
    status: str
    growth_percent: float | None


@dataclass(frozen=True)
class MonthSummary:
    year: int
    month: str
    region: str
    revenue: float
    profit: float
    orders: int
    margin_percent: float | None
    target: float | None
    revenue_last_year: float | None
    target_percent: float | None
    status: str
    growth_percent: float | None



@dataclass(frozen=True)
class CategorySummary:
    year: int
    category: str
    revenue: float
    profit: float
    orders: int
    margin_percent: float | None


@dataclass(frozen=True)
class SegmentSummary:
    year: int
    segment: str
    revenue: float
    profit: float
    orders: int
    margin_percent: float | None


@dataclass(frozen=True)
class ChannelSummary:
    year: int
    channel: str
    revenue: float
    profit: float
    orders: int
    margin_percent: float | None


@dataclass(frozen=True)
class ProductSummary:
    year: int
    product_name: str
    category: str
    revenue: float
    profit: float
    orders: int
    margin_percent: float | None



@dataclass(frozen=True)
class MonthTotal:
    month: str
    revenue: float
    target: float | None
