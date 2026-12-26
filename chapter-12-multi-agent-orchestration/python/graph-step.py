class Step(MultiAgentBase):
    """A graph node that runs plain Python against the shared case."""

    def __init__(self, name: str, work):
        super().__init__()
        self.id = name
        self._work = work

    async def invoke_async(self, task, invocation_state=None, **kwargs):
        self._work(invocation_state["case"])
        return MultiAgentResult(status=Status.COMPLETED)


def _passes_rules(state, *, invocation_state):
    return not invocation_state["case"]["failures"]


def _fails_rules(state, *, invocation_state):
    return bool(invocation_state["case"]["failures"])
