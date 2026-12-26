@contextmanager
def span(name, **attributes):
    """Open a child span so each model call and tool call is visible."""
    if _tracer is None:
        yield
        return
    with _tracer.start_as_current_span(name) as current:
        for key, value in attributes.items():
            current.set_attribute(f"meridian.{key}", value)
        yield
