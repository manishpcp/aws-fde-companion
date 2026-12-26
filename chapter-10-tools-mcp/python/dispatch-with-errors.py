def run(api, tool, args):
    try:
        return dispatch(api, tool, args)
    except ApiError as error:
        return {"error": {"code": error.code, "status": error.status,
                          "message": error.message}}
