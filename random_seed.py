import random

from comfy_api.latest import IO


class RandomSeedFromInput(IO.ComfyNode):
    @classmethod
    def define_schema(cls):
        return IO.Schema(
            node_id="RandomSeedFromInput",
            search_aliases=[
                "random seed",
                "randomize seed",
                "fresh seed",
            ],
            display_name="Random Seed From Input",
            description=(
                "Ignores the input seed and generates a new random 32-bit seed."
            ),
            category="utils",
            inputs=[
                IO.Int.Input(
                    "seed",
                    default=0,
                    min=0,
                    max=0xFFFFFFFF,
                    tooltip=(
                        "Input seed is used only to trigger execution. "
                        "Its value is ignored."
                    ),
                ),
            ],
            outputs=[
                IO.Int.Output(
                    display_name="seed",
                ),
            ],
            not_idempotent=True,
        )

    @classmethod
    def execute(cls, seed) -> IO.NodeOutput:
        return IO.NodeOutput(
            random.getrandbits(32)
        )
