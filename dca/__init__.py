# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""dca —— 定投组合回测与稳健性检验框架。

快速开始：
    from dca import Portfolio, analysis
    p = Portfolio.from_yaml("configs/default.yaml")
    r = p.returns()
    print(analysis.rolling_table(r, p.weights))
"""

from . import analysis, engine, sources
from .portfolio import Asset, Portfolio

__version__ = "0.1.0"
__all__ = ["Portfolio", "Asset", "engine", "analysis", "sources"]
