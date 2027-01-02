"""Duplicate a cost card along with its detail lines."""

import os

from django.core.files.base import ContentFile
from django.db import models, transaction

from revision.costcard.services import create_cost_card_version

from .models import (
    CostCard,
    CostCardColorStoneLine,
    CostCardDiamondLine,
    CostCardFinishLine,
)

CARD_EXCLUDED_FIELDS = {
    'id',
    'revision',
    'revision_of',
    'creation_date',
    'creation_user',
    'created_at',
    'updated_at',
    # MPTT tree fields must be assigned by the tree manager
    'tree_id',
    'lft',
    'rght',
    'level',
    # Barcodes must stay unique to the original record
    'barcode_data',
    'barcode_hash',
}

LINE_EXCLUDED_FIELDS = {'id', 'cost_card', 'created_at', 'updated_at'}


def copy_file(file_field):
    """Return an independent copy of a stored file."""
    with file_field.open('rb'):
        content = file_field.read()

    return ContentFile(content, name=os.path.basename(file_field.name))


def copy_fields(source, target, excluded_fields):
    """Copy concrete field values from source to target."""
    for field in source._meta.fields:
        if field.name in excluded_fields:
            continue

        value = getattr(source, field.name)

        if isinstance(field, models.FileField):
            if value:
                setattr(target, field.name, copy_file(value))
        else:
            setattr(target, field.name, value)


def copy_lines(lines, model, new_card):
    """Copy a set of cost card lines onto the new cost card."""
    for original_line in lines:
        new_line = model()
        copy_fields(original_line, new_line, LINE_EXCLUDED_FIELDS)
        new_line.cost_card = new_card
        new_line.save()


@transaction.atomic
def duplicate_cost_card(cost_card, user=None):
    """Create a copy of a cost card, linked to the original as its parent."""
    new_card = CostCard()
    copy_fields(cost_card, new_card, CARD_EXCLUDED_FIELDS)

    new_card.revision_of = cost_card
    new_card.creation_user = user
    # Part.save() assigns the next cost card number when this is empty
    new_card.revision = None
    new_card.save()

    copy_lines(cost_card.diamond_lines.all(), CostCardDiamondLine, new_card)
    copy_lines(cost_card.colorstone_lines.all(), CostCardColorStoneLine, new_card)
    copy_lines(cost_card.finish_lines.all(), CostCardFinishLine, new_card)

    create_cost_card_version(cost_card=new_card, user=user)

    return new_card