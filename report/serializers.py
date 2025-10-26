from rest_framework import serializers
from .models import (
    Accountheads, Addressbook, Users, Reporttable, Staffs, Departments,
    Trialbalance, Rawmaterialwastelog, Rawmaterialwastelogmanager,
    Bill, Charges, Chargemanager, Chargecategories, Transactions, Clients, Rooms, Stays,
    Vendors, Expenses
)
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer












class AccountheadDetailSerializer(serializers.ModelSerializer):
    """Simplified serializer for nested account head data"""
    class Meta:
        model = Accountheads
        # fields = ['id', 'description']
        fields = '__all__'

class VendorDetailSerializer(serializers.ModelSerializer):
    """Simplified serializer for nested vendor data"""
    class Meta:
        model = Vendors
        fields = ['id', 'name', 'address', 'phone', 'mobile', 'email', 'city', 'state', 'country', 'comment']

class AccountheadsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Accountheads
        fields = '__all__'

class AddressbookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Addressbook
        fields = '__all__'

class ReporttableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reporttable
        fields = '__all__'

class UsersSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['id', 'username', 'email', 'password', 'staffid', 'comment', 'usertype']

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        user = self.user
        data['user'] = UsersSerializer(user).data
        return data

class StaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staffs
        fields = ["id", "fullname"]

class StaffDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staffs
        fields = ['id', 'fullname']

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departments
        fields = ["id", "name"]

class DepartmentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departments
        fields = ['id', 'name']

class TrialBalanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trialbalance
        # fields = ["id", "amount", "category"]
        fields = '__all__'


class RawWasteLogManagerSerializer(serializers.ModelSerializer):
    staffresponsible = StaffDetailSerializer(read_only=True)
    department = DepartmentDetailSerializer(read_only=True)
    createdby = StaffDetailSerializer(read_only=True)
    trialid = TrialBalanceSerializer(read_only=True)

    class Meta:
        model = Rawmaterialwastelogmanager
        fields = [
            "id", "date", "time", "purchasecategory", "wasteno",
            "staffresponsible", "department", "totalcost",
            "wastereason", "createdby", "trialid"
        ]

class ChargeCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Chargecategories
        fields = ['categoryid', 'category_description']

class ChargeManagerSerializer(serializers.ModelSerializer):
    charge_category = ChargeCategorySerializer(read_only=True)
    id = serializers.IntegerField(source='code', read_only=True)

    class Meta:
        model = Chargemanager
        fields = [
            'id', 'code', 'charge_type', 'description', 'standard_charge', 'chargecode',
            'inventoryid', 'active', 'stockqty', 'reorderlevel', 'purchaseprice',
            'barcode', 'manufacturerbarcode', 'profit', 'itemimage', 'itemstatus',
            'charge_category'
        ]

class ChargesListSerializer(serializers.ModelSerializer):
    chargeby = StaffDetailSerializer(read_only=True)
    bill = serializers.PrimaryKeyRelatedField(source='bill_no', read_only=True)
    user = serializers.PrimaryKeyRelatedField(read_only=True)
    charge_type = serializers.CharField(source='chargecode.charge_type', read_only=True)
    stockqty = serializers.IntegerField(source='chargecode.stockqty', read_only=True)
    purchaseprice = serializers.DecimalField(max_digits=19, decimal_places=4, read_only=True)
    profit = serializers.DecimalField(max_digits=19, decimal_places=4, read_only=True)
    charge_category = serializers.CharField(source='chargecode.charge_category.category_description', read_only=True)
    chargecode_id = serializers.IntegerField(source='chargecode.code', read_only=True)
    unit_charge = serializers.DecimalField(max_digits=19, decimal_places=4, read_only=True)
    departmentid = serializers.StringRelatedField(read_only=True)
    item = serializers.SerializerMethodField()

    class Meta:
        model = Charges
        fields = [
            'code', 'charge_date', 'charge_time', 'chargecode_id', 'unit_charge', 'total', 'unit', 'charge_type',
            'final_payable', 'departmentid', 'chargeby', 'bill', 'user', 'charge_type',
            'stockqty', 'purchaseprice', 'profit', 'charge_category', 'item', 'status'
        ]

    def get_item(self, obj):
        if obj.chargecode:
            return {
                'id': obj.chargecode.code,
                'name': obj.chargecode.description,
                'description': obj.chargecode.description,
                'stock_quantity': obj.chargecode.stockqty,
            }
        return None

class ChargesWriteSerializer(serializers.ModelSerializer):
    departmentid = serializers.StringRelatedField(read_only=True)
    chargeby = StaffDetailSerializer(read_only=True)
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Charges
        fields = [
            'code', 'charge_date', 'charge_time', 'chargecode', 'unit_charge', 'unit',
            'total', 'final_payable', 'bill_no', 'taxpercent', 'taxamount', 'discountpercent',
            'discountamount', 'chargeby', 'status', 'dateto', 'finalpurchaseprice',
            'departmentid', 'posstatus', 'manaulchargereceiptno', 'description', 'user',
            'purchaseprice', 'profit', 'status'
        ]
        read_only_fields = [
            'code', 'user', 'departmentid', 'chargeby', 'total', 'final_payable',
            'taxamount', 'discountamount', 'finalpurchaseprice'
        ]

class ChargesReadSerializer(serializers.ModelSerializer):
    departmentid = serializers.StringRelatedField(read_only=True)
    chargeby = StaffDetailSerializer(read_only=True)
    user = serializers.PrimaryKeyRelatedField(read_only=True)
    charge_type = serializers.CharField(source='chargecode.charge_type', read_only=True)
    stockqty = serializers.IntegerField(source='chargecode.stockqty', read_only=True)
    charge_category = serializers.CharField(source='chargecode.charge_category.category_description', read_only=True)
    standard_charge = serializers.DecimalField(source='chargecode.standard_charge', read_only=True, max_digits=19, decimal_places=4)

    class Meta:
        model = Charges
        fields = [
            'code', 'charge_date', 'charge_time', 'chargecode', 'unit_charge', 'unit',
            'total', 'final_payable', 'bill_no', 'taxpercent', 'taxamount', 'discountpercent',
            'discountamount', 'chargeby', 'status', 'dateto', 'finalpurchaseprice',
            'departmentid', 'posstatus', 'manaulchargereceiptno', 'description', 'user',
            'charge_type', 'stockqty', 'purchaseprice', 'profit', 'charge_category', 'standard_charge', 'status'
        ]
        read_only_fields = [
            'code', 'user', 'departmentid', 'chargeby', 'total', 'final_payable',
            'taxamount', 'discountamount', 'finalpurchaseprice', 'charge_type',
            'stockqty', 'charge_category', 'standard_charge'
        ]

class ChargesSerializer(serializers.ModelSerializer):
    chargeby = StaffDetailSerializer(read_only=True)
    departmentid = serializers.StringRelatedField(read_only=True)
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Charges
        fields = [
            'code', 'charge_date', 'charge_time', 'chargecode', 'unit_charge', 'unit',
            'total', 'final_payable', 'bill_no', 'taxpercent', 'taxamount', 'discountpercent',
            'discountamount', 'chargeby', 'status', 'dateto', 'finalpurchaseprice',
            'departmentid', 'posstatus', 'manaulchargereceiptno', 'description', 'user',
            'purchaseprice', 'profit', 'status'
        ]

class BillSerializer(serializers.ModelSerializer):
    billedby = StaffDetailSerializer(read_only=True)
    servingstaff = StaffDetailSerializer(read_only=True)
    departmentid = DepartmentDetailSerializer(read_only=True)
    charges = ChargesSerializer(source='charges_set', many=True, read_only=True)

    class Meta:
        model = Bill
        fields = [
            'bill_no', 'bill_date', 'bill_time', 'billing_category', 'comment',
            'final_bill', 'bill_status', 'bill_balance', 'total_charge', 'taxpercent',
            'tax_amount', 'discountpercent', 'discount_amount', 'stayid', 'billedby',
            'paidamount', 'clientname', 'accountheadid', 'trialid', 'viewstatus',
            'sendstatus', 'servingstaff', 'departmentid', 'posstatus', 'charges'
        ]

class BillTransactionSerializer(serializers.ModelSerializer):
    billed_by = StaffSerializer(source='billedby', read_only=True)
    department = DepartmentSerializer(source='departmentid', read_only=True)
    bill_details = serializers.SerializerMethodField()

    class Meta:
        model = Transactions
        fields = [
            'transaction_code', 'transaction_date', 'transaction_type', 'sub_type',
            'payment_mode', 'compesation_amount', 'category', 'created_by', 'comment',
            'totalamount', 'status', 'bill_details', 'billed_by', 'department'
        ]

    def get_bill_details(self, obj):
        if hasattr(obj, 'bill_no') and obj.bill_no:
            bill = obj.bill_no
            return {
                'bill_no': bill.bill_no,
                'bill_date': bill.bill_date,
                'bill_time': bill.bill_time,
                'billing_category': bill.billing_category,
                'comment': bill.comment,
                'final_bill': bill.final_bill,
                'bill_status': bill.bill_status,
                'bill_balance': bill.bill_balance,
                'total_charge': bill.total_charge,
                'taxpercent': bill.taxpercent,
                'tax_amount': bill.tax_amount,
                'discountpercent': bill.discountpercent,
                'discount_amount': bill.discount_amount,
                'client_name': bill.clientname,
                'pos_status': bill.posstatus,
            }
        return None

class BillForPOSSerializer(serializers.ModelSerializer):
    charges = ChargesSerializer(many=True, source='charges_set', read_only=True)
    billed_by = StaffSerializer(source='billedby', read_only=True)
    serving_staff = StaffSerializer(source='servingstaff', read_only=True)

    class Meta:
        model = Bill
        fields = [
            'bill_no', 'bill_date', 'bill_time', 'billing_category', 'comment',
            'final_bill', 'bill_status', 'bill_balance', 'total_charge', 'taxpercent',
            'tax_amount', 'discountpercent', 'discount_amount', 'stayid', 'clientname',
            'paidamount', 'posstatus', 'billed_by', 'serving_staff', 'charges'
        ]

class BillDepartmentSerializer(serializers.ModelSerializer):
    billed_by = StaffSerializer(source='billedby', read_only=True)
    department = DepartmentSerializer(source='departmentid', read_only=True)

    class Meta:
        model = Bill
        fields = [
            'bill_no', 'bill_date', 'bill_time', 'billing_category', 'comment',
            'final_bill', 'bill_status', 'bill_balance', 'total_charge', 'taxpercent',
            'tax_amount', 'discountpercent', 'discount_amount', 'stayid', 'clientname',
            'posstatus', 'billed_by', 'department'
        ]















class RoomSerializer(serializers.ModelSerializer):
    chargeid = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Rooms
        fields = ['id', 'code', 'description', 'status', 'chargeid', 'cardno', 'lockno', 'cardhex', 'roomstatus', 'reservationstatus', 'floor', 'amorpm', 'features']

class StaySerializer(serializers.ModelSerializer):
    checked_in_by = StaffSerializer(source='checkedinby', read_only=True)
    checked_out_by = StaffSerializer(source='checkedoutby', read_only=True)
    room = RoomSerializer(read_only=True)
    bills = BillSerializer(many=True, source='bill_set', read_only=True)

    class Meta:
        model = Stays
        fields = ['id', 'checkingdate', 'totalnights', 'checkoutdate', 'status', 'room', 'checked_in_by', 'checked_out_by', 'bills']

    def to_representation(self, instance):
        try:
            data = super().to_representation(instance)
            return data
        except Exception as e:
            # Build data manually if there's an exception
            data = {
                'id': instance.id,
                'checkingdate': instance.checkingdate,
                'totalnights': instance.totalnights,
                'checkoutdate': instance.checkoutdate,
                'status': instance.status,
            }

            # Handle room data carefully
            try:
                if instance.room:
                    data['room'] = RoomSerializer(instance.room).data
                else:
                    data['room'] = None
            except Exception:
                data['room'] = None

            # Handle staff data carefully
            try:
                data['checked_in_by'] = StaffSerializer(instance.checkedinby).data if instance.checkedinby else None
            except Exception:
                data['checked_in_by'] = None

            try:
                data['checked_out_by'] = StaffSerializer(instance.checkedoutby).data if instance.checkedoutby else None
            except Exception:
                data['checked_out_by'] = None

            # Handle bills data carefully
            try:
                if hasattr(instance, 'bill_set'):
                    bills = instance.bill_set.all()
                    bills_data = []
                    for bill in bills:
                        bill_data = {
                            'bill_no': bill.bill_no,
                            'bill_date': bill.bill_date,
                            'bill_time': bill.bill_time,
                            'billing_category': bill.billing_category,
                            'final_bill': bill.final_bill,
                            'bill_status': bill.bill_status,
                            'bill_balance': bill.bill_balance,
                            'total_charge': bill.total_charge,
                            'paidamount': bill.paidamount,
                            'clientname': bill.clientname,
                            'status': bill.bill_status,
                        }

                        # Add staff info
                        if bill.billedby:
                            bill_data['billedby'] = StaffSerializer(bill.billedby).data
                        if bill.servingstaff:
                            bill_data['servingstaff'] = StaffSerializer(bill.servingstaff).data

                        # Add charges
                        try:
                            charges = bill.charges_set.all()
                            charges_data = []
                            for charge in charges:
                                charge_data = ChargesSerializer(charge).data
                                charges_data.append(charge_data)
                            bill_data['charges'] = charges_data
                        except Exception:
                            bill_data['charges'] = []

                        bills_data.append(bill_data)
                    data['bills'] = bills_data
                else:
                    data['bills'] = []
            except Exception:
                data['bills'] = []

            return data

class ClientReportSerializer(serializers.ModelSerializer):
    stays = StaySerializer(many=True, read_only=True)
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Clients
        fields = ['id', 'fullname', 'firstname', 'lastname', 'phone', 'mobile', 'address', 'email', 'company', 'stays', 'user', 'status']

    def to_representation(self, instance):
        try:
            data = super().to_representation(instance)

            # Always try to include all stays data
            stays_data = []
            for stay in instance.stays.all():
                try:
                    # Get complete stay data including bills and charges
                    stay_data = StaySerializer(stay, context=self.context).data

                    # Ensure bills are populated
                    if not stay_data.get('bills'):
                        bills_data = []
                        for bill in stay.bill_set.all():
                            try:
                                bill_data = BillSerializer(bill, context=self.context).data
                                bills_data.append(bill_data)
                            except Exception:
                                continue
                        stay_data['bills'] = bills_data

                    stays_data.append(stay_data)
                except Exception:
                    # If a single stay fails, continue with others
                    continue

            data['stays'] = stays_data
            return data

        except Exception as e:
            # Fallback ensuring at least basic data is returned
            data = {
                'id': instance.id,
                'fullname': instance.fullname,
                'firstname': instance.firstname,
                'lastname': instance.lastname,
                'phone': instance.phone,
                'mobile': instance.mobile,
                'address': instance.address,
                'email': instance.email,
                'company': instance.company,
                'status': instance.status,
                'user': instance.user.id if instance.user else None,
                'stays': []
            }

            # Try to get stays even in error case
            try:
                stays_data = []
                for stay in instance.stays.all():
                    try:
                        stay_data = StaySerializer(stay, context=self.context).data
                        stays_data.append(stay_data)
                    except Exception:
                        continue
                data['stays'] = stays_data
            except Exception:
                data['stays'] = []

            return data

class ClientReportWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clients
        fields = ['id', 'fullname', 'firstname', 'lastname', 'phone', 'mobile', 'address', 'email', 'company', 'user','status']

class ClientReportListSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Clients
        fields = ['id', 'fullname', 'firstname', 'lastname', 'phone', 'email', 'company', 'user', 'status']






















# Expense Serializers
class ExpenseListSerializer(serializers.ModelSerializer):
    """Serializer for listing expenses with related data"""
    paid_to = AccountheadDetailSerializer(read_only=True)
    cashbank = AccountheadDetailSerializer(read_only=True)
    vendor = VendorDetailSerializer(read_only=True)
    created_by = StaffDetailSerializer(read_only=True)
    trialid = TrialBalanceSerializer(read_only=True)

    class Meta:
        model = Expenses
        fields = [
            'expenseid', 'expense_date', 'expensetime', 'amount',
            'paid_to', 'cashbank', 'comment', 'created_by',
            'vendor', 'voucherno', 'expensetype', 'trialid', 'status'
        ]

class ExpenseWriteSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating expenses"""
    paid_to = AccountheadDetailSerializer(required=False)
    cashbank = AccountheadDetailSerializer(required=False)
    vendor = VendorDetailSerializer(required=False)
    trialid = TrialBalanceSerializer(required=False)

    class Meta:
        model = Expenses
        fields = [
            'expenseid', 'expense_date', 'expensetime', 'amount',
            'paid_to', 'cashbank', 'comment', 'created_by',
            'vendor', 'voucherno', 'expensetype', 'trialid', 'status'
        ]
        read_only_fields = ['expenseid']

    def create(self, validated_data):
        # Extract nested data
        paid_to_data = validated_data.pop('paid_to', None)
        cashbank_data = validated_data.pop('cashbank', None)
        vendor_data = validated_data.pop('vendor', None)
        trialid_data = validated_data.pop('trialid', None)

        # Handle paid_to
        if paid_to_data:
            paid_to_obj, _ = Accountheads.objects.get_or_create(**paid_to_data)
            validated_data['paid_to_id'] = paid_to_obj.id

        # Handle cashbank
        if cashbank_data:
            cashbank_obj, _ = Accountheads.objects.get_or_create(**cashbank_data)
            validated_data['cashbank_id'] = cashbank_obj.id

        # Handle vendor
        if vendor_data:
            vendor_obj, _ = Vendors.objects.get_or_create(**vendor_data)
            validated_data['vendor_id'] = vendor_obj.id

        # Handle trialid
        if trialid_data:
            trialid_obj, _ = Trialbalance.objects.get_or_create(**trialid_data)
            validated_data['trialid_id'] = trialid_obj.id

        return super().create(validated_data)

    def update(self, instance, validated_data):
        # Extract nested data
        paid_to_data = validated_data.pop('paid_to', None)
        cashbank_data = validated_data.pop('cashbank', None)
        vendor_data = validated_data.pop('vendor', None)
        trialid_data = validated_data.pop('trialid', None)

        # Handle paid_to
        if paid_to_data:
            paid_to_obj, _ = Accountheads.objects.get_or_create(**paid_to_data)
            instance.paid_to = paid_to_obj

        # Handle cashbank
        if cashbank_data:
            cashbank_obj, _ = Accountheads.objects.get_or_create(**cashbank_data)
            instance.cashbank = cashbank_obj

        # Handle vendor
        if vendor_data:
            vendor_obj, _ = Vendors.objects.get_or_create(**vendor_data)
            instance.vendor = vendor_obj

        # Handle trialid
        if trialid_data:
            trialid_obj, _ = Trialbalance.objects.get_or_create(**trialid_data)
            instance.trialid = trialid_obj

        return super().update(instance, validated_data)

class ExpenseDetailSerializer(ExpenseListSerializer):
    """Detailed serializer for single expense view"""
    # Inherits all fields from ExpenseListSerializer
    pass




















































# class RoomSerializer(serializers.ModelSerializer):
#     chargeid = ChargeManagerSerializer(read_only=True)

#     class Meta:
#         model = Rooms
#         fields = ['id', 'code', 'description', 'status', 'chargeid', 'cardno', 'lockno', 'cardhex', 'roomstatus', 'reservationstatus', 'floor', 'amorpm', 'features']

#     def to_representation(self, instance):
#         try:
#             # Check if instance is actually a Room
#             if not isinstance(instance, Rooms):
#                 return None
#             return super().to_representation(instance)
#         except Exception:
#             return None

# class StaySerializer(serializers.ModelSerializer):
#     checked_in_by = StaffSerializer(source='checkedinby', read_only=True)
#     checked_out_by = StaffSerializer(source='checkedoutby', read_only=True)
#     room = serializers.SerializerMethodField()
#     bills = BillSerializer(many=True, source='bill_set', read_only=True)

#     class Meta:
#         model = Stays
#         fields = ['id', 'checkingdate', 'checkingtime', 'totalnights',
#                  'checkoutdate', 'checkouttime', 'status', 'room',
#                  'checked_in_by', 'checked_out_by', 'adult', 'child', 'bills']

#     def get_room(self, instance):
#         try:
#             if hasattr(instance, 'room') and instance.room:
#                 if isinstance(instance.room, Rooms):
#                     return RoomSerializer(instance.room).data
#             return None
#         except Exception:
#             return None

#     def to_representation(self, instance):
#         try:
#             data = super().to_representation(instance)
#             # Ensure room is properly handled
#             data['room'] = self.get_room(instance)
#             return data
#         except Exception:
#             return {
#                 'id': instance.id,
#                 'checkingdate': instance.checkingdate,
#                 'checkingtime': instance.checkingtime,
#                 'totalnights': instance.totalnights,
#                 'checkoutdate': instance.checkoutdate,
#                 'checkouttime': instance.checkouttime,
#                 'status': instance.status,
#                 'room': None,
#                 'checked_in_by': StaffSerializer(instance.checkedinby).data if instance.checkedinby else None,
#                 'checked_out_by': StaffSerializer(instance.checkedoutby).data if instance.checkedoutby else None,
#                 'adult': instance.adult,
#                 'child': instance.child,
#                 'bills': []
#             }

# class ClientReportSerializer(serializers.ModelSerializer):
#     stays = StaySerializer(many=True, read_only=True, source='stays_set')
#     user = serializers.PrimaryKeyRelatedField(read_only=True)

#     class Meta:
#         model = Clients
#         fields = ['id', 'fullname', 'firstname', 'lastname', 'phone',
#                  'mobile', 'address', 'email', 'company', 'stays', 'user', 'status']

#     def to_representation(self, instance):
#         try:
#             data = super().to_representation(instance)
#             # Ensure stays is always included
#             if 'stays' not in data:
#                 data['stays'] = []
#             # Handle stays data safely
#             if hasattr(instance, 'stays_set'):
#                 stays_data = []
#                 for stay in instance.stays_set.all():
#                     stay_data = StaySerializer(stay).data
#                     stays_data.append(stay_data)
#                 data['stays'] = stays_data
#             return data
#         except AttributeError:
#             data = super(serializers.ModelSerializer, self).to_representation(instance)
#             data['stays'] = []
#             return data

# class ClientReportWriteSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Clients
#         fields = ['id', 'fullname', 'firstname', 'lastname', 'phone',
#                  'mobile', 'address', 'email', 'company', 'user', 'status']

# class ClientReportListSerializer(serializers.ModelSerializer):
#     user = serializers.PrimaryKeyRelatedField(read_only=True)

#     class Meta:
#         model = Clients
#         fields = ['id', 'fullname', 'firstname', 'lastname', 'phone',
#                  'email', 'company', 'user', 'status']





# # Expense Serializers
# class ExpenseListSerializer(serializers.ModelSerializer):
#     """Serializer for listing expenses with related data"""
#     paid_to = AccountheadDetailSerializer(read_only=True)
#     cashbank = AccountheadDetailSerializer(read_only=True)
#     vendor = VendorDetailSerializer(read_only=True)
#     created_by = StaffDetailSerializer(read_only=True)
#     trialid = TrialBalanceSerializer(read_only=True)

#     class Meta:
#         model = Expenses
#         fields = [
#             'expenseid', 'expense_date', 'expensetime', 'amount',
#             'paid_to', 'cashbank', 'comment', 'created_by',
#             'vendor', 'voucherno', 'expensetype', 'trialid', 'status'
#         ]

# class ExpenseWriteSerializer(serializers.ModelSerializer):
#     """Serializer for creating/updating expenses"""
#     class Meta:
#         model = Expenses
#         fields = [
#             'expenseid', 'expense_date', 'expensetime', 'amount',
#             'paid_to', 'cashbank', 'comment', 'created_by',
#             'vendor', 'voucherno', 'expensetype', 'trialid', 'status'
#         ]
#         read_only_fields = ['expenseid']

# class ExpenseDetailSerializer(ExpenseListSerializer):
#     """Detailed serializer for single expense view"""
#     # Inherits all fields from ExpenseListSerializer
#     # Add any additional fields or methods specific to detailed view
#     pass






















































