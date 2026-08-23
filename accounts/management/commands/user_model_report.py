from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from orders.models import Order


class Command(BaseCommand):
    help = "activeなUser model・password hash・外部キー参照を表示する"

    def handle(self, *args, **options):
        User = get_user_model()
        user, _ = User.objects.update_or_create(
            username="sato",
            defaults={
                "display_name": "佐藤",
                "email": "sato@example.com",
            },
        )
        user.set_password("local-password-2026")
        user.save(update_fields=["password"])
        order, _ = Order.objects.get_or_create(customer=user, reference="ORDER-001")

        self.stdout.write(f"active model: {User._meta.label}")
        self.stdout.write(f"username field: {User.USERNAME_FIELD}")
        self.stdout.write(
            f"password verified: {user.check_password('local-password-2026')}"
        )
        self.stdout.write(f"order customer: {order.customer.display_name}")
