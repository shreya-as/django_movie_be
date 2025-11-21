

def get_region(request):
    """
    Determine the region from the request.

    Priority:
    1. Header: X-Region: asia
    3. Default: 'default'
    """
    return request.headers.get('X-Region', 'default')
