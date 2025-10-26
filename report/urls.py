from django.urls import path, include
from rest_framework import routers
from . import views
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.response import Response
from rest_framework import status
from .serializers import UsersSerializer, CustomTokenObtainPairSerializer
from django.contrib.auth import authenticate
from rest_framework import permissions
from rest_framework import generics


# Register viewsets for DRF router
router = routers.DefaultRouter()
router.register(r'accountheads', views.AccountheadsViewSet)
router.register(r'addressbook', views.AddressbookViewSet)

router.register(r'users', views.UsersViewSet)
router.register(r'Reporttable', views.ReporttableViewSet)
router.register(r'wastelogs', views.RawWasteLogManagerViewSet, basename='wastelogs')
router.register(r'bills', views.BillViewSet, basename='bills')
router.register(r'charges', views.ChargesViewSet, basename='charges')
router.register(r'charge-managers', views.ChargeManagerViewSet, basename='charge-managers')
router.register(r'charge-categories', views.ChargeCategoryViewSet, basename='charge-categories')
router.register(r'staffs', views.StaffViewSet, basename='staffs')
router.register(r'departments', views.DepartmentViewSet, basename='departments')
router.register(r'bill-pos', views.BillPOSViewSet, basename='bill-pos'),
router.register(r'bills-department', views.BillDepartmentViewSet, basename='bills-department')
router.register(r'client-report', views.ClientReportViewSet, basename='client-report')
router.register(r'sync', views.SyncViewSet, basename='sync')
router.register(r'expenses', views.ExpenseViewSet, basename='expenses')







class CustomTokenObtainPairView(TokenObtainPairView):
	serializer_class = CustomTokenObtainPairSerializer

urlpatterns = [
	path('auth/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
	path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
	path('', include(router.urls)),
]
