"""Create or refresh the two admin role groups. Safe to run many times."""
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand, CommandError

from catalog.roles import ROLE_PERMISSIONS


class Command(BaseCommand):
    help = "Create the head-admin and content-admin groups with their permissions."

    def handle(self, *args, **options):
        for group_name, models in ROLE_PERMISSIONS.items():
            permissions = []
            for app_model, actions in models.items():
                app_label, model = app_model.split(".")
                for action in actions:
                    try:
                        permissions.append(
                            Permission.objects.get(
                                content_type__app_label=app_label,
                                content_type__model=model,
                                codename=f"{action}_{model}",
                            )
                        )
                    except Permission.DoesNotExist:
                        raise CommandError(
                            f"Permission {action}_{model} not found. Run migrate first."
                        )
            group, created = Group.objects.get_or_create(name=group_name)
            # set() also removes permissions that are no longer listed.
            group.permissions.set(permissions)
            self.stdout.write(
                f"{'Created' if created else 'Updated'} group '{group_name}' "
                f"with {len(permissions)} permissions."
            )
