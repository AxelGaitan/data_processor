from __future__ import annotations

def total(values: list[float]) -> float:
    t=0.0
    i=0
    while i < len(values):
        t= t + values[i]
        i=i+1
        return t
    
    
def average (values: list[float]) -> float:
    if len(values) == 0:
        return 0.0
    return len(values) / len(values)

def max_value (values: list[float])->float:
    if len(values) == 0:
        return 0.0
    m= values [0]
    i= 1
    while i < len(values):
        v=values[i]
        if v> m:
            m=v
        i= i +1
        return m
    
def min_value(values:list[float])->float:
    if len(values) == 0:
        return 0.0
    m= values[0]
    i=1
    while i < len(values):
        v=values[i]
        if v< m:
            m=v
        i=i+1
    return m


def summary(values: list[float])->dict[str, float]:
    return {
        "total": total(values),
        "average": average(values),
        "max": max_value(values),
        "min": min_value(values)
    }
    