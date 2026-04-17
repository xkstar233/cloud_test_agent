from __future__ import annotations

from typing import Callable, Dict, List

from cloud_test_agent.models import Context

SkillFn = Callable[[Context], None]


class SkillRegistry:
    def __init__(self) -> None:
        self._skills: Dict[str, SkillFn] = {}

    def register(self, name: str, fn: SkillFn) -> None:
        self._skills[name] = fn

    def get(self, name: str) -> SkillFn:
        if name not in self._skills:
            raise KeyError(f"Skill not registered: {name}")
        return self._skills[name]

    def run_chain(self, names: List[str], ctx: Context) -> None:
        for name in names:
            fn = self.get(name)
            ctx.add_observation("skill", f"Running skill: {name}", skill=name)
            fn(ctx)
