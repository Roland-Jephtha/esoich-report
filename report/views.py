from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema_view, extend_schema, OpenApiExample
from django.utils import timezone
from django.db.models import Q
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework import permissions
from django.apps import apps
from rest_framework.exceptions import ValidationError
import logging
from drf_spectacular.utils import (
    extend_schema_view,
    extend_schema,
    OpenApiExample,
    OpenApiParameter,
    OpenApiTypes
)

from .serializers import (
    AccountheadsSerializer, AddressbookSerializer, UsersSerializer,
    RawWasteLogManagerSerializer, ReporttableSerializer, BillSerializer,
    ChargesSerializer, ChargesListSerializer, ChargesWriteSerializer, ChargesReadSerializer,
    ChargeManagerSerializer, ChargeCategorySerializer, StaffSerializer, DepartmentSerializer,
    BillTransactionSerializer, BillForPOSSerializer, BillDepartmentSerializer,
    ClientReportSerializer, ClientReportWriteSerializer, ClientReportListSerializer,
    ExpenseListSerializer, ExpenseWriteSerializer, ExpenseDetailSerializer
)

from .models import (
    Users, Rawmaterialwastelogmanager, Accountheads, Addressbook,
    Charges, Chargemanager, Chargecategories, Staffs, Departments,
    Reporttable, Bill, Transactions, Clients, Rooms, Stays,
    Vendors, Expenses, Trialbalance
)

logger = logging.getLogger(__name__)

@extend_schema_view(
    list=extend_schema(tags=['BillPOS'], description="List all POS bills with charges."),
    retrieve=extend_schema(tags=['BillPOS'], description="Retrieve a POS bill by ID."),
)
class BillPOSViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.prefetch_related(
        'charges_set__chargecode',
        'billedby',
        'servingstaff',
        'charges_set__chargeby'
    ).all()
    serializer_class = BillForPOSSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['bill_no', 'billing_category', 'posstatus']

@extend_schema_view(
    list=extend_schema(
        tags=['Raw Waste Logs'],
        description="List all raw material waste logs with related staff, department, and trial balance info."
    ),
    retrieve=extend_schema(
        tags=['Raw Waste Logs'],
        description="Retrieve details of a specific raw material waste log by ID."
    ),
    create=extend_schema(
        tags=['Raw Waste Logs'],
        description="Create a new raw material waste log entry."
    ),
    update=extend_schema(
        tags=['Raw Waste Logs'],
        description="Update an existing raw material waste log entry."
    ),
    partial_update=extend_schema(
        tags=['Raw Waste Logs'],
        description="Partially update an existing raw material waste log entry."
    ),
    destroy=extend_schema(
        tags=['Raw Waste Logs'],
        description="Delete a raw material waste log entry."
    ),
)
class RawWasteLogManagerViewSet(viewsets.ModelViewSet):
    queryset = Rawmaterialwastelogmanager.objects.all().select_related(
        "staffresponsible", "department", "createdby", "trialid"
    )
    serializer_class = RawWasteLogManagerSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['Users'], description="List all users."),
    retrieve=extend_schema(tags=['Users'], description="Retrieve a user."),
    create=extend_schema(tags=['Users'], description="Create a user or superuser."),
    update=extend_schema(tags=['Users'], description="Update a user."),
    partial_update=extend_schema(tags=['Users'], description="Partially update a user."),
    destroy=extend_schema(tags=['Users'], description="Delete a user."),
)
class UsersViewSet(viewsets.ModelViewSet):
    queryset = Users.objects.all()
    serializer_class = UsersSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['Accountheads'], description="List all account heads."),
    retrieve=extend_schema(tags=['Accountheads'], description="Retrieve an account head."),
    create=extend_schema(tags=['Accountheads'], description="Create an account head."),
    update=extend_schema(tags=['Accountheads'], description="Update an account head."),
    partial_update=extend_schema(tags=['Accountheads'], description="Partially update an account head."),
    destroy=extend_schema(tags=['Accountheads'], description="Delete an account head."),
)
class AccountheadsViewSet(viewsets.ModelViewSet):
    queryset = Accountheads.objects.all()
    serializer_class = AccountheadsSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['Addressbook'], description="List all address book entries."),
    retrieve=extend_schema(tags=['Addressbook'], description="Retrieve an address book entry."),
    create=extend_schema(tags=['Addressbook'], description="Create an address book entry."),
    update=extend_schema(tags=['Addressbook'], description="Update an address book entry."),
    partial_update=extend_schema(tags=['Addressbook'], description="Partially update an address book entry."),
    destroy=extend_schema(tags=['Addressbook'], description="Delete an address book entry."),
)
class AddressbookViewSet(viewsets.ModelViewSet):
    queryset = Addressbook.objects.all()
    serializer_class = AddressbookSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['Reporttable'], description="List all results."),
    retrieve=extend_schema(tags=['Reporttable'], description="Retrieve a result."),
    create=extend_schema(tags=['Reporttable'], description="Create a result."),
    update=extend_schema(tags=['Reporttable'], description="Update a result."),
    partial_update=extend_schema(tags=['Reporttable'], description="Partially update a result."),
    destroy=extend_schema(tags=['Reporttable'], description="Delete a result."),
)
class ReporttableViewSet(viewsets.ModelViewSet):
    queryset = Reporttable.objects.all()
    serializer_class = ReporttableSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['Bills'], description="List all bills."),
    retrieve=extend_schema(tags=['Bills'], description="Retrieve a bill by ID."),
    create=extend_schema(tags=['Bills'], description="Create a new bill."),
    update=extend_schema(tags=['Bills'], description="Update a bill."),
    partial_update=extend_schema(tags=['Bills'], description="Partially update a bill."),
    destroy=extend_schema(tags=['Bills'], description="Delete a bill."),
)
class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    serializer_class = BillSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]





@extend_schema_view(
    list=extend_schema(
        tags=['Charges'],
        description="""List all charges with filtering options.

        Query Parameters:
        - chargeby: Filter by staff ID (numeric) or staff name (text)
        - charge_date: Filter by date (YYYY-MM-DD)
        - charge_time: Filter by time
        - status: Filter by status

        Note: When any filter is applied, pagination is disabled for the request.
        For regular users, only shows charges where they are the chargeby, billedby or servingstaff.
        Superusers see all charges."""
    ),
    retrieve=extend_schema(tags=['Charges'], description="Retrieve a charge by ID."),
    create=extend_schema(tags=['Charges'], description="Create a new charge."),
    update=extend_schema(tags=['Charges'], description="Update an existing charge."),
    partial_update=extend_schema(tags=['Charges'], description="Partially update an existing charge."),
    destroy=extend_schema(tags=['Charges'], description="Delete a charge."),
)



class ChargesViewSet(viewsets.ModelViewSet):
    queryset = Charges.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    pagination_class = PageNumberPagination

    def get_serializer_class(self):
        if self.action == 'list':
            return ChargesListSerializer
        elif self.action == 'retrieve':
            return ChargesReadSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return ChargesWriteSerializer
        return ChargesSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        request = self.request
        user = getattr(request, 'user', None)
        # if unauthenticated, return none
        if not user or not user.is_authenticated:
            return qs.none()

        # gather filter params
        q_chargeby = request.query_params.get('chargeby')
        q_charge_date = request.query_params.get('charge_date')
        q_charge_time = request.query_params.get('charge_time')
        q_status = request.query_params.get('status')

        # if any filter param present, disable pagination for this request
        if q_chargeby or q_charge_date or q_charge_time or q_status:
            self.pagination_class = None

        # start with base access control: superuser sees everything, others see only their staff-scoped records
        if user.is_superuser:
            base_qs = qs
        else:
            staff = getattr(user, 'staffid', None)
            if not staff:
                return qs.none()
            base_qs = qs.filter(
                Q(chargeby=staff) |
                Q(bill_no__billedby=staff) |
                Q(bill_no__servingstaff=staff)
            ).distinct()

        # apply additional filters
        qs = base_qs
        if q_chargeby:
            # allow either staff id or staff name (contains)
            if q_chargeby.isdigit():
                qs = qs.filter(chargeby__id=int(q_chargeby))
            else:
                qs = qs.filter(chargeby__fullname__icontains=q_chargeby)

        if q_charge_date:
            # try matching date portion (YYYY-MM-DD)
            qs = qs.filter(charge_date__date=q_charge_date)

        if q_charge_time:
            qs = qs.filter(charge_time__icontains=q_charge_time)

        if q_status:
            qs = qs.filter(status__icontains=q_status)

        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)











@extend_schema_view(
    list=extend_schema(tags=['ChargeManager'], description="List all charge managers."),
    retrieve=extend_schema(tags=['ChargeManager'], description="Retrieve a charge manager."),
)
class ChargeManagerViewSet(viewsets.ModelViewSet):
    queryset = Chargemanager.objects.all()
    serializer_class = ChargeManagerSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['charge_type', 'description', 'itemstatus', 'charge_category__category_description']

@extend_schema_view(
    list=extend_schema(tags=['ChargeCategories'], description="List all charge categories."),
    retrieve=extend_schema(tags=['ChargeCategories'], description="Retrieve a charge category."),
)
class ChargeCategoryViewSet(viewsets.ModelViewSet):
    queryset = Chargecategories.objects.all()
    serializer_class = ChargeCategorySerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['Staffs'], description="List all staff members."),
    retrieve=extend_schema(tags=['Staffs'], description="Retrieve a staff member."),
)
class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staffs.objects.all()
    serializer_class = StaffSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['Departments'], description="List all departments."),
    retrieve=extend_schema(tags=['Departments'], description="Retrieve a department."),
)
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Departments.objects.all()
    serializer_class = DepartmentSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

@extend_schema_view(
    list=extend_schema(tags=['BillTransaction'], description="List all transactions with related bill info."),
    retrieve=extend_schema(tags=['BillTransaction'], description="Retrieve a transaction by ID."),
)
class BillTransactionViewSet(viewsets.ModelViewSet):
    queryset = Transactions.objects.select_related(
        'bill_no', 'bill_no__billedby', 'bill_no__departmentid', 'created_by'
    ).all()
    serializer_class = BillTransactionSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = [
        'bill_no__bill_no', 'bill_no__billing_category', 'bill_no__bill_status',
        'bill_no__departmentid__name', 'category', 'bill_no__billedby__fullname',
        'bill_no__posstatus', 'payment_mode'
    ]

@extend_schema_view(
    list=extend_schema(tags=['BillDepartment'], description="List bills with department info."),
    retrieve=extend_schema(tags=['BillDepartment'], description="Retrieve a bill by ID."),
)
class BillDepartmentViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.select_related('billedby', 'departmentid').all()
    serializer_class = BillDepartmentSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = [
        'bill_no', 'billing_category', 'bill_status', 'posstatus', 'billedby', 'departmentid'
    ]






from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from .models import Clients
from .serializers import (
    StaySerializer,
    ClientReportSerializer,
    ClientReportWriteSerializer,
    StaffSerializer,
    BillSerializer
)


@extend_schema_view(
    list=extend_schema(
        tags=['ClientReport'],
        description="""List client occupancy with nested stays, rooms, bills, and charges.

        Query Parameters:
        - checkedinby: Filter by check-in staff name (contains search)
        - checkedoutby: Filter by check-out staff name (contains search)
        - status: Filter by stay status
        - fullname: Filter by client's full name (searches first name, last name and full name)
        - email: Filter by client's email address (contains search)

        The response includes:
        - Client details (name, contact info, etc.)
        - All stays with their check-in/out information
        - Room details for each stay
        - Associated bills and charges

        Note: Regular users only see their assigned clients.
        Superusers see all clients."""
    ),
    retrieve=extend_schema(
        tags=['ClientReport'],
        description="Retrieve a complete client occupancy report by ID including all stays, rooms, bills and charges."
    ),
    create=extend_schema(
        tags=['ClientReport'],
        description="Create a new client. For regular users, client will be automatically assigned to the creating user."
    ),
    update=extend_schema(
        tags=['ClientReport'],
        description="Update client information. Regular users can only update their assigned clients."
    ),
    partial_update=extend_schema(
        tags=['ClientReport'],
        description="Partially update client information. Regular users can only update their assigned clients."
    ),
    destroy=extend_schema(
        tags=['ClientReport'],
        description="Delete a client record. Regular users can only delete their assigned clients."
    ),
)














class ClientReportViewSet(viewsets.ModelViewSet):
    """
    Client management endpoint providing CRUD operations and stay history.

    This endpoint implements user-based access control:
    - Regular users can only access their assigned clients
    - Superusers can access all clients

    Available operations:
    - List all clients (filtered by user) with complete stay information
    - Get detailed client information including stay history
    - Create new client records (assigned to current user)
    - Update client information (full or partial)
    - Delete client records
    - Retrieve stay history for specific clients
    """
    permission_classes = [IsAuthenticated]
    serializer_class = ClientReportSerializer  # Set default serializer

    def get_queryset(self):
        """
        Filter clients based on user permissions and query parameters:
        - Superusers see all clients with their stays and related data
        - Regular users see only their assigned clients
        - Supports filtering by:
          * checkedinby, checkedoutby staff names
          * stay status
          * client fullname
          * client email
        """
        user = self.request.user
        # Start with base queryset including all needed relations
        qs = Clients.objects.select_related(
            'user'
        ).prefetch_related(
            'stays',
            'stays__checkedinby',
            'stays__checkedoutby',
            'stays__room',  # Chargemanager record referenced by stays.room
            'stays__room__charge_category',  # Chargemanager -> charge_category (charge category info)
            'stays__bill_set',  # Bills
            'stays__bill_set__billedby',  # Billed by staff
            'stays__bill_set__servingstaff',  # Serving staff
            'stays__bill_set__departmentid',  # Department info
            'stays__bill_set__charges_set',  # Bill charges
            'stays__bill_set__charges_set__chargeby',  # Charge staff
            'stays__bill_set__charges_set__chargecode',  # Charge details
            'stays__bill_set__charges_set__chargecode__charge_category'  # Charge categories
        ).distinct()

        # For non-superusers, filter to see only their assigned clients
        if not user.is_superuser:
            qs = qs.filter(user=user)

        # Get query parameters
        checkedin_by = self.request.query_params.get('checkedinby')
        checkedout_by = self.request.query_params.get('checkedoutby')
        status = self.request.query_params.get('status')
        fullname = self.request.query_params.get('fullname')
        email = self.request.query_params.get('email')

        # Apply client fullname filter
        if fullname:
            qs = qs.filter(
                Q(fullname__icontains=fullname) |
                Q(firstname__icontains=fullname) |
                Q(lastname__icontains=fullname)
            ).distinct()

        # Apply client email filter
        if email:
            qs = qs.filter(email__icontains=email).distinct()

        # Apply staff name filters
        if checkedin_by:
            name_q = checkedin_by
            qs = qs.filter(
                Q(stays__checkedinby__fullname__icontains=name_q) |
                Q(stays__checkedinby__firstname__icontains=name_q) |
                Q(stays__checkedinby__lastname__icontains=name_q)
            ).distinct()

        if checkedout_by:
            name_q = checkedout_by
            qs = qs.filter(
                Q(stays__checkedoutby__fullname__icontains=name_q) |
                Q(stays__checkedoutby__firstname__icontains=name_q) |
                Q(stays__checkedoutby__lastname__icontains=name_q)
            ).distinct()

        # Apply status filter
        if status:
            qs = qs.filter(stays__status__icontains=status).distinct()

        return qs

    def get_serializer_class(self):
        """
        Select appropriate serializer based on action:
        - Write operations use ClientReportWriteSerializer
        - Read operations (list and retrieve) use ClientReportSerializer
        """
        if self.action in ['create', 'update', 'partial_update']:
            return ClientReportWriteSerializer
        return ClientReportSerializer  # Used for both list and retrieve

    def perform_create(self, serializer):
        """
        Assign client to current user unless they're a superuser.
        Superusers can assign clients to any user.
        """
        user = self.request.user
        if not user.is_superuser:
            serializer.save(user=user)
        else:
            serializer.save()

    def create(self, request, *args, **kwargs):
        """Create a new client with the provided information."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        response_serializer = ClientReportSerializer(serializer.instance)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    def retrieve(self, request, *args, **kwargs):
        """Retrieve detailed information about a specific client including their stay history."""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """Completely update a client's information."""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        response_serializer = ClientReportSerializer(serializer.instance)
        return Response(response_serializer.data)

    def destroy(self, request, *args, **kwargs):
        """Delete a client record permanently."""
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=['get'])
    def stays(self, request, pk=None):
        """Get all stays for a specific client including room details and billing information."""
        client = self.get_object()
        stays = client.stays.all()
        serializer = StaySerializer(stays, many=True)
        return Response(serializer.data)















# class ClientReportViewSet(viewsets.ModelViewSet):
#     """
#     Client management endpoint providing CRUD operations and stay history.

#     This endpoint implements user-based access control:
#     - Regular users can only access their assigned clients
#     - Superusers can access all clients

#     Available operations:
#     - List all clients (filtered by user) with complete stay information
#     - Get detailed client information including stay history
#     - Create new client records (assigned to current user)
#     - Update client information (full or partial)
#     - Delete client records
#     - Retrieve stay history for specific clients
#     """
#     permission_classes = [IsAuthenticated]
#     serializer_class = ClientReportSerializer  # Set default serializer

#     def get_queryset(self):
#         """
#         Filter clients based on user permissions and query parameters:
#         - Superusers see all clients with their stays and related data
#         - Regular users see only their assigned clients
#         - Supports filtering by:
#           * checkedinby, checkedoutby staff names
#           * stay status
#           * client fullname
#           * client email
#         """
#         user = self.request.user
#         # Start with base queryset including all needed relations
#         qs = Clients.objects.select_related(
#             'user'
#         ).prefetch_related(
#             'stays',
#             'stays__checkedinby',
#             'stays__checkedoutby',
#             'stays__room',  # Room basic data
#             'stays__room__chargeid',  # Room charge info
#             'stays__bill_set',  # Bills
#             'stays__bill_set__billedby',  # Billed by staff
#             'stays__bill_set__servingstaff',  # Serving staff
#             'stays__bill_set__departmentid',  # Department info
#             'stays__bill_set__charges_set',  # Bill charges
#             'stays__bill_set__charges_set__chargeby',  # Charge staff
#             'stays__bill_set__charges_set__chargecode',  # Charge details
#             'stays__bill_set__charges_set__chargecode__charge_category'  # Charge categories
#         ).distinct()

#         # For non-superusers, filter to see only their assigned clients
#         if not user.is_superuser:
#             qs = qs.filter(user=user)

#         # Get query parameters
#         checkedin_by = self.request.query_params.get('checkedinby')
#         checkedout_by = self.request.query_params.get('checkedoutby')
#         status = self.request.query_params.get('status')
#         fullname = self.request.query_params.get('fullname')
#         email = self.request.query_params.get('email')

#         # Apply client fullname filter
#         if fullname:
#             qs = qs.filter(
#                 Q(fullname__icontains=fullname) |
#                 Q(firstname__icontains=fullname) |
#                 Q(lastname__icontains=fullname)
#             ).distinct()

#         # Apply client email filter
#         if email:
#             qs = qs.filter(email__icontains=email).distinct()

#         # Apply staff name filters
#         if checkedin_by:
#             name_q = checkedin_by
#             qs = qs.filter(
#                 Q(stays__checkedinby__fullname__icontains=name_q) |
#                 Q(stays__checkedinby__firstname__icontains=name_q) |
#                 Q(stays__checkedinby__lastname__icontains=name_q)
#             ).distinct()

#         if checkedout_by:
#             name_q = checkedout_by
#             qs = qs.filter(
#                 Q(stays__checkedoutby__fullname__icontains=name_q) |
#                 Q(stays__checkedoutby__firstname__icontains=name_q) |
#                 Q(stays__checkedoutby__lastname__icontains=name_q)
#             ).distinct()

#         # Apply status filter
#         if status:
#             qs = qs.filter(stays__status__icontains=status).distinct()

#         return qs

#     def get_serializer_class(self):
#         """
#         Select appropriate serializer based on action:
#         - Write operations use ClientReportWriteSerializer
#         - Read operations (list and retrieve) use ClientReportSerializer
#         """
#         if self.action in ['create', 'update', 'partial_update']:
#             return ClientReportWriteSerializer
#         return ClientReportSerializer  # Used for both list and retrieve

#     def perform_create(self, serializer):
#         """
#         Assign client to current user unless they're a superuser.
#         Superusers can assign clients to any user.
#         """
#         user = self.request.user
#         if not user.is_superuser:
#             serializer.save(user=user)
#         else:
#             serializer.save()

#     def create(self, request, *args, **kwargs):
#         """Create a new client with the provided information."""
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         self.perform_create(serializer)
#         response_serializer = ClientReportSerializer(serializer.instance)
#         return Response(response_serializer.data, status=status.HTTP_201_CREATED)

#     def retrieve(self, request, *args, **kwargs):
#         """Retrieve detailed information about a specific client including their stay history."""
#         instance = self.get_object()
#         serializer = self.get_serializer(instance)
#         return Response(serializer.data)

#     def update(self, request, *args, **kwargs):
#         """Completely update a client's information."""
#         partial = kwargs.pop('partial', False)
#         instance = self.get_object()
#         serializer = self.get_serializer(instance, data=request.data, partial=partial)
#         serializer.is_valid(raise_exception=True)
#         self.perform_update(serializer)
#         response_serializer = ClientReportSerializer(serializer.instance)
#         return Response(response_serializer.data)

#     def destroy(self, request, *args, **kwargs):
#         """Delete a client record permanently."""
#         instance = self.get_object()
#         self.perform_destroy(instance)
#         return Response(status=status.HTTP_204_NO_CONTENT)

#     @action(detail=True, methods=['get'])
#     def stays(self, request, pk=None):
#         """Get all stays for a specific client including room details and billing information."""
#         client = self.get_object()
#         stays = client.stays.all()
#         serializer = StaySerializer(stays, many=True)
#         return Response(serializer.data)



























# class ClientReportViewSet(viewsets.ModelViewSet):
#     """
#     Client management endpoint providing CRUD operations and stay history.

#     This endpoint implements user-based access control:
#     - Regular users can only access their assigned clients
#     - Superusers can access all clients

#     Available operations:
#     - List all clients (filtered by user) with complete stay information
#     - Get detailed client information including stay history
#     - Create new client records (assigned to current user)
#     - Update client information (full or partial)
#     - Delete client records
#     - Retrieve stay history for specific clients
#     """
#     permission_classes = [IsAuthenticated]
#     serializer_class = ClientReportSerializer  # Set default serializer

#     def get_queryset(self):
#         """
#         Filter clients based on user permissions and query parameters:
#         - Superusers see all clients
#         - Regular users see only their assigned clients
#         - Supports filtering by:
#           * checkedinby, checkedoutby staff names
#           * stay status
#           * client fullname
#           * client email
#         """
#         user = self.request.user
#         # Start with base queryset
#         qs = Clients.objects.select_related('user').prefetch_related('stays', 'stays__checkedinby', 'stays__checkedoutby')

#         # Apply user-based filtering
#         if not user.is_superuser:
#             qs = qs.filter(user=user)

#         # Get query parameters
#         checkedin_by = self.request.query_params.get('checkedinby')
#         checkedout_by = self.request.query_params.get('checkedoutby')
#         status = self.request.query_params.get('status')
#         fullname = self.request.query_params.get('fullname')
#         email = self.request.query_params.get('email')

#         # Apply client fullname filter
#         if fullname:
#             qs = qs.filter(
#                 Q(fullname__icontains=fullname) |
#                 Q(firstname__icontains=fullname) |
#                 Q(lastname__icontains=fullname)
#             ).distinct()

#         # Apply client email filter
#         if email:
#             qs = qs.filter(email__icontains=email).distinct()

#         # Apply staff name filters
#         if checkedin_by:
#             name_q = checkedin_by
#             qs = qs.filter(
#                 Q(stays__checkedinby__fullname__icontains=name_q) |
#                 Q(stays__checkedinby__firstname__icontains=name_q) |
#                 Q(stays__checkedinby__lastname__icontains=name_q)
#             ).distinct()

#         if checkedout_by:
#             name_q = checkedout_by
#             qs = qs.filter(
#                 Q(stays__checkedoutby__fullname__icontains=name_q) |
#                 Q(stays__checkedoutby__firstname__icontains=name_q) |
#                 Q(stays__checkedoutby__lastname__icontains=name_q)
#             ).distinct()

#         # Apply status filter
#         if status:
#             qs = qs.filter(stays__status__icontains=status).distinct()

#         return qs

#     def get_serializer_class(self):
#         """
#         Select appropriate serializer based on action:
#         - Write operations use ClientReportWriteSerializer
#         - Read operations (list and retrieve) use ClientReportSerializer
#         """
#         if self.action in ['create', 'update', 'partial_update']:
#             return ClientReportWriteSerializer
#         return ClientReportSerializer  # Used for both list and retrieve

#     def perform_create(self, serializer):
#         """
#         Assign client to current user unless they're a superuser.
#         Superusers can assign clients to any user.
#         """
#         user = self.request.user
#         if not user.is_superuser:
#             serializer.save(user=user)
#         else:
#             serializer.save()

#     def create(self, request, *args, **kwargs):
#         """Create a new client with the provided information."""
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         self.perform_create(serializer)
#         response_serializer = ClientReportSerializer(serializer.instance)
#         return Response(response_serializer.data, status=status.HTTP_201_CREATED)

#     def retrieve(self, request, *args, **kwargs):
#         """Retrieve detailed information about a specific client including their stay history."""
#         instance = self.get_object()
#         serializer = self.get_serializer(instance)
#         return Response(serializer.data)

#     def update(self, request, *args, **kwargs):
#         """Completely update a client's information."""
#         partial = kwargs.pop('partial', False)
#         instance = self.get_object()
#         serializer = self.get_serializer(instance, data=request.data, partial=partial)
#         serializer.is_valid(raise_exception=True)
#         self.perform_update(serializer)
#         response_serializer = ClientReportSerializer(serializer.instance)
#         return Response(response_serializer.data)

#     def destroy(self, request, *args, **kwargs):
#         """Delete a client record permanently."""
#         instance = self.get_object()
#         self.perform_destroy(instance)
#         return Response(status=status.HTTP_204_NO_CONTENT)

#     @action(detail=True, methods=['get'])
#     def stays(self, request, pk=None):
#         """Get all stays for a specific client including room details and billing information."""
#         client = self.get_object()
#         stays = client.stays_set.all()
#         serializer = StaySerializer(stays, many=True)
#         return Response(serializer.data)




















@extend_schema_view(
    list=extend_schema(
        tags=['Expenses'],
        description="""List all expenses with related information and filtering options.

        Query Parameters:
        - expense_date_from: Filter expenses from this date (YYYY-MM-DD)
        - expense_date_to: Filter expenses up to this date (YYYY-MM-DD)
        - expense_type: Filter by expense type
        - vendor: Filter by vendor ID (numeric) or vendor name (text)
        - created_by: Filter by staff ID (numeric) or staff name (text) who created the expense
        - voucher_no: Filter by voucher number

        The response includes related details from:
        - Paid to account head
        - Cash/bank account
        - Vendor information
        - Created by staff details
        - Trial balance reference"""
    ),
    retrieve=extend_schema(
        tags=['Expenses'],
        description="Get detailed information about a specific expense including all related data."
    ),
    create=extend_schema(
        tags=['Expenses'],
        description="Create a new expense record with related information."
    ),
    update=extend_schema(
        tags=['Expenses'],
        description="Update an existing expense record."
    ),
    partial_update=extend_schema(
        tags=['Expenses'],
        description="Partially update an existing expense record."
    ),
    destroy=extend_schema(
        tags=['Expenses'],
        description="Delete an expense record."
    ),
)






class ExpenseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing expenses. Implements filtering and CRUD operations.
    Similar to the stored procedure [dbo].[Sp_FillExpense] but with additional features.
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'list':
            return ExpenseListSerializer
        elif self.action == 'retrieve':
            return ExpenseDetailSerializer
        return ExpenseWriteSerializer

    def get_queryset(self):
        queryset = Expenses.objects.select_related(
            'paid_to',
            'cashbank',
            'vendor',
            'created_by',
            'trialid'
        )

        # Get filter parameters
        expense_date_from = self.request.query_params.get('expense_date_from')
        expense_date_to = self.request.query_params.get('expense_date_to')
        expense_type = self.request.query_params.get('expense_type')
        vendor = self.request.query_params.get('vendor')
        created_by = self.request.query_params.get('created_by')
        voucher_no = self.request.query_params.get('voucher_no')

        # Apply filters
        if expense_date_from:
            queryset = queryset.filter(expense_date__gte=expense_date_from)
        if expense_date_to:
            queryset = queryset.filter(expense_date__lte=expense_date_to)
        if expense_type:
            queryset = queryset.filter(expensetype__icontains=expense_type)
        if vendor:
            queryset = queryset.filter(
                Q(vendor__name__icontains=vendor) |
                Q(vendor__id=vendor if vendor.isdigit() else None)
            )
        if created_by:
            queryset = queryset.filter(
                Q(created_by__fullname__icontains=created_by) |
                Q(created_by__id=created_by if created_by.isdigit() else None)
            )
        if voucher_no:
            queryset = queryset.filter(voucherno__icontains=voucher_no)

        return queryset

    def perform_create(self, serializer):
        data = self.request.data.copy()
        # Handle trial balance
        trial_data = data.get('trialid')
        if isinstance(trial_data, dict):
            trial_obj, _ = Trialbalance.objects.get_or_create(**trial_data)
            serializer.validated_data['trialid'] = trial_obj
        elif trial_data:
            try:
                trial_obj = Trialbalance.objects.get(pk=trial_data)
                serializer.validated_data['trialid'] = trial_obj
            except Trialbalance.DoesNotExist:
                pass
        # Handle vendor
        vendor_data = data.get('vendor')
        if isinstance(vendor_data, dict):
            vendor_obj, _ = Vendors.objects.get_or_create(**vendor_data)
            serializer.validated_data['vendor'] = vendor_obj
        elif vendor_data:
            try:
                vendor_obj = Vendors.objects.get(pk=vendor_data)
                serializer.validated_data['vendor'] = vendor_obj
            except Vendors.DoesNotExist:
                pass
        # Handle paid_to
        paid_to_data = data.get('paid_to')
        if isinstance(paid_to_data, dict):
            paid_to_obj, _ = Accountheads.objects.get_or_create(**paid_to_data)
            serializer.validated_data['paid_to'] = paid_to_obj
        elif paid_to_data:
            try:
                paid_to_obj = Accountheads.objects.get(pk=paid_to_data)
                serializer.validated_data['paid_to'] = paid_to_obj
            except Accountheads.DoesNotExist:
                pass
        # Handle cashbank
        cashbank_data = data.get('cashbank')
        if isinstance(cashbank_data, dict):
            cashbank_obj, _ = Accountheads.objects.get_or_create(**cashbank_data)
            serializer.validated_data['cashbank'] = cashbank_obj
        elif cashbank_data:
            try:
                cashbank_obj = Accountheads.objects.get(pk=cashbank_data)
                serializer.validated_data['cashbank'] = cashbank_obj
            except Accountheads.DoesNotExist:
                pass
        serializer.save()

    def perform_update(self, serializer):
        data = self.request.data.copy()
        # Handle trial balance
        trial_data = data.get('trialid')
        if isinstance(trial_data, dict):
            trial_obj, _ = Trialbalance.objects.get_or_create(**trial_data)
            serializer.validated_data['trialid'] = trial_obj
        elif trial_data:
            try:
                trial_obj = Trialbalance.objects.get(pk=trial_data)
                serializer.validated_data['trialid'] = trial_obj
            except Trialbalance.DoesNotExist:
                pass
        # Handle vendor
        vendor_data = data.get('vendor')
        if isinstance(vendor_data, dict):
            vendor_obj, _ = Vendors.objects.get_or_create(**vendor_data)
            serializer.validated_data['vendor'] = vendor_obj
        elif vendor_data:
            try:
                vendor_obj = Vendors.objects.get(pk=vendor_data)
                serializer.validated_data['vendor'] = vendor_obj
            except Vendors.DoesNotExist:
                pass
        # Handle paid_to
        paid_to_data = data.get('paid_to')
        if isinstance(paid_to_data, dict):
            paid_to_obj, _ = Accountheads.objects.get_or_create(**paid_to_data)
            serializer.validated_data['paid_to'] = paid_to_obj
        elif paid_to_data:
            try:
                paid_to_obj = Accountheads.objects.get(pk=paid_to_data)
                serializer.validated_data['paid_to'] = paid_to_obj
            except Accountheads.DoesNotExist:
                pass
        # Handle cashbank
        cashbank_data = data.get('cashbank')
        if isinstance(cashbank_data, dict):
            cashbank_obj, _ = Accountheads.objects.get_or_create(**cashbank_data)
            serializer.validated_data['cashbank'] = cashbank_obj
        elif cashbank_data:
            try:
                cashbank_obj = Accountheads.objects.get(pk=cashbank_data)
                serializer.validated_data['cashbank'] = cashbank_obj
            except Accountheads.DoesNotExist:
                pass
        serializer.save()

    def perform_destroy(self, instance):
        # When deleting an expense, we don't delete the related objects
        # (Trialbalance, Vendor, Accountheads) as they might be used elsewhere
        # We just delete the expense itself
        instance.delete()





















# class ExpenseViewSet(viewsets.ModelViewSet):
#     """
#     ViewSet for managing expenses. Implements filtering and CRUD operations.
#     Similar to the stored procedure [dbo].[Sp_FillExpense] but with additional features.
#     """
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get_serializer_class(self):
#         if self.action == 'list':
#             return ExpenseListSerializer
#         elif self.action == 'retrieve':
#             return ExpenseDetailSerializer
#         return ExpenseWriteSerializer

#     def get_queryset(self):
#         queryset = Expenses.objects.select_related(
#             'paid_to',
#             'cashbank',
#             'vendor',
#             'created_by',
#             'trialid'
#         )

#         # Get filter parameters
#         expense_date_from = self.request.query_params.get('expense_date_from')
#         expense_date_to = self.request.query_params.get('expense_date_to')
#         expense_type = self.request.query_params.get('expense_type')
#         vendor = self.request.query_params.get('vendor')
#         created_by = self.request.query_params.get('created_by')
#         voucher_no = self.request.query_params.get('voucher_no')

#         # Apply filters
#         if expense_date_from:
#             queryset = queryset.filter(expense_date__gte=expense_date_from)
#         if expense_date_to:
#             queryset = queryset.filter(expense_date__lte=expense_date_to)
#         if expense_type:
#             queryset = queryset.filter(expensetype__icontains=expense_type)
#         if vendor:
#             queryset = queryset.filter(
#                 Q(vendor__name__icontains=vendor) |
#                 Q(vendor__id=vendor if vendor.isdigit() else None)
#             )
#         if created_by:
#             queryset = queryset.filter(
#                 Q(created_by__fullname__icontains=created_by) |
#                 Q(created_by__id=created_by if created_by.isdigit() else None)
#             )
#         if voucher_no:
#             queryset = queryset.filter(voucherno__icontains=voucher_no)

#         return queryset

#     def perform_create(self, serializer):
#         serializer.save()





























@extend_schema_view(
    create=extend_schema(
        tags=['Sync'],
        summary="Sync data to the live API",
        description="""Sync data to the live API. This endpoint handles batch operations for creating, updating, and deleting records.""",
        responses={
            200: {
                "description": "Sync operation results",
            }
        }
    )
)
class SyncViewSet(viewsets.ViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    model_mapping = {
        "bill": "report.Bill",
        "charges": "report.Charges",
        "accountheads": "report.Accountheads",
        "addressbook": "report.Addressbook",
        "users": "report.Users",
        "reporttable": "report.Reporttable",
        "wastelogs": "report.Rawmaterialwastelogmanager",
        "chargemanager": "report.Chargemanager",
        "chargecategories": "report.Chargecategories",
        "staffs": "report.Staffs",
        "departments": "report.Departments",
        "transactions": "report.Transactions",
        "clients": "report.Clients"
    }

    serializer_mapping = {
        "bill": BillSerializer,
        "charges": ChargesWriteSerializer,
        "accountheads": AccountheadsSerializer,
        "addressbook": AddressbookSerializer,
        "users": UsersSerializer,
        "reporttable": ReporttableSerializer,
        "wastelogs": RawWasteLogManagerSerializer,
        "chargemanager": ChargeManagerSerializer,
        "chargecategories": ChargeCategorySerializer,
        "staffs": StaffSerializer,
        "departments": DepartmentSerializer,
        "transactions": BillTransactionSerializer,
        "clients": ClientReportSerializer
    }

    def get_model(self, model_name):
        model_path = self.model_mapping.get(model_name)
        if not model_path:
            raise ValidationError({"error": f"Invalid model '{model_name}'"})
        try:
            return apps.get_model(model_path)
        except LookupError:
            raise ValidationError({"error": f"Model '{model_name}' not found"})

    def _get_serializer_class(self, model_name):
        return self.serializer_mapping.get(model_name)

    def create(self, request):
        try:
            model_name = request.data.get("model")
            sync_data = request.data.get("data", [])

            if not model_name or not sync_data:
                return Response(
                    {"error": "Both model and data fields are required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            model_class = self.get_model(model_name)
            user = request.user
            results = {"success": [], "failed": []}

            for item in sync_data:
                try:
                    action = item.get("action")
                    payload = item.get("payload", {})
                    local_id = item.get("id")

                    if not action or not payload:
                        results["failed"].append({
                            "id": local_id,
                            "error": "Missing action or payload"
                        })
                        continue

                    if action == "create":
                        if hasattr(model_class, 'user'):
                            payload['user'] = user.id
                        elif hasattr(model_class, 'user_id'):
                            payload['user_id'] = user.id

                        serializer_class = self._get_serializer_class(model_name)
                        serializer = serializer_class(data=payload)
                        if serializer.is_valid():
                            instance = serializer.save()
                            results["success"].append({
                                "id": local_id,
                                "action": "create",
                                "remote_id": instance.id
                            })
                        else:
                            results["failed"].append({
                                "id": local_id,
                                "error": str(serializer.errors)
                            })

                    elif action == "update":
                        record_id = payload.get("id")
                        if not record_id:
                            results["failed"].append({
                                "id": local_id,
                                "error": "Record ID is required for update operations"
                            })
                            continue

                        try:
                            if hasattr(model_class, 'user'):
                                instance = model_class.objects.get(id=record_id, user=user)
                            elif hasattr(model_class, 'user_id'):
                                instance = model_class.objects.get(id=record_id, user_id=user.id)
                            else:
                                instance = model_class.objects.get(id=record_id)

                            serializer_class = self._get_serializer_class(model_name)
                            serializer = serializer_class(instance, data=payload, partial=True)
                            if serializer.is_valid():
                                serializer.save()
                                results["success"].append({
                                    "id": local_id,
                                    "action": "update",
                                    "remote_id": instance.id
                                })
                            else:
                                results["failed"].append({
                                    "id": local_id,
                                    "error": str(serializer.errors)
                                })
                        except model_class.DoesNotExist:
                            results["failed"].append({
                                "id": local_id,
                                "error": f"Record with id {record_id} not found or you don't have permission to access it"
                            })

                    elif action == "delete":
                        record_id = payload.get("id")
                        if not record_id:
                            results["failed"].append({
                                "id": local_id,
                                "error": "Record ID is required for delete operations"
                            })
                            continue

                        try:
                            if hasattr(model_class, 'user'):
                                instance = model_class.objects.get(id=record_id, user=user)
                            elif hasattr(model_class, 'user_id'):
                                instance = model_class.objects.get(id=record_id, user_id=user.id)
                            else:
                                instance = model_class.objects.get(id=record_id)

                            instance.delete()
                            results["success"].append({
                                "id": local_id,
                                "action": "delete",
                                "remote_id": record_id
                            })
                        except model_class.DoesNotExist:
                            results["failed"].append({
                                "id": local_id,
                                "error": f"Record with id {record_id} not found or you don't have permission to access it"
                            })

                    else:
                        results["failed"].append({
                            "id": local_id,
                            "error": f"Invalid action: {action}"
                        })

                except Exception as e:
                    logger.error(f"Error processing sync operation {local_id}: {str(e)}")
                    results["failed"].append({
                        "id": local_id,
                        "error": str(e)
                    })

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error(f"Sync process failed: {str(e)}")
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )