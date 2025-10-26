from rest_framework.pagination import PageNumberPagination


class SmallResultsSetPagination(PageNumberPagination):
    """Smaller default page size and allowed page_size query param with cap.

    - default page_size: 10
    - allow client to set ?page_size= up to max_page_size (100)
    """
    # Reduce default page size to make responses much smaller
    page_size = 10
    # Disable client-controlled page_size to prevent large requests from clients
    page_size_query_param = None
    # Cap maximum page size conservatively
    max_page_size = 20
