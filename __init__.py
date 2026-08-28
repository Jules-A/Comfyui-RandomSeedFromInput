from typing_extensions import override

from comfy_api.latest import ComfyExtension

from .random_seed import RandomSeedFromInput


class RandomSeedFromInputExtension(ComfyExtension):
    @override
    async def get_node_list(self) -> list[type]:
        return [
            RandomSeedFromInput,
        ]


async def comfy_entrypoint() -> RandomSeedFromInputExtension:
    return RandomSeedFromInputExtension()
