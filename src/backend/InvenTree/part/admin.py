"""Admin class definitions for the 'part' app."""

from django.contrib import admin

from part import models


@admin.register(models.Part)
class PartAdmin(admin.ModelAdmin):
    """Admin class for the Part model."""

    list_display = ('full_name', 'description', 'total_stock', 'category')

    list_filter = ('active', 'assembly', 'is_template', 'virtual')

    search_fields = (
        'name',
        'description',
        'category__name',
        'category__description',
        'IPN',
    )

    autocomplete_fields = [
        'variant_of',
        'category',
        'default_location',
        'bom_checked_by',
        'creation_user',
    ]

    inlines = []


@admin.register(models.PartPricing)
class PartPricingAdmin(admin.ModelAdmin):
    """Admin class for PartPricing model."""

    list_display = ('part', 'overall_min', 'overall_max')

    autocomplete_fields = ['part']


@admin.register(models.PartStocktake)
class PartStocktakeAdmin(admin.ModelAdmin):
    """Admin class for PartStocktake model."""

    list_display = ['part', 'date', 'quantity']


@admin.register(models.PartCategory)
class PartCategoryAdmin(admin.ModelAdmin):
    """Admin class for the PartCategory model."""

    list_display = ('name', 'pathstring', 'description')

    search_fields = ('name', 'description')

    autocomplete_fields = ('parent', 'default_location')


@admin.register(models.PartRelated)
class PartRelatedAdmin(admin.ModelAdmin):
    """Class to manage PartRelated objects."""

    autocomplete_fields = ('part_1', 'part_2')


@admin.register(models.PartTestTemplate)
class PartTestTemplateAdmin(admin.ModelAdmin):
    """Admin class for the PartTestTemplate model."""

    list_display = ('part', 'test_name', 'required')
    readonly_fields = ['key']

    autocomplete_fields = ('part',)


@admin.register(models.BomItem)
class BomItemAdmin(admin.ModelAdmin):
    """Admin class for the BomItem model."""

    list_display = ('part', 'sub_part', 'quantity')

    search_fields = (
        'part__name',
        'part__description',
        'sub_part__name',
        'sub_part__description',
    )

    autocomplete_fields = ('part', 'sub_part')


@admin.register(models.PartSellPriceBreak)
class PartSellPriceBreakAdmin(admin.ModelAdmin):
    """Admin class for the PartSellPriceBreak model."""

    class Meta:
        """Metaclass options."""

        model = models.PartSellPriceBreak

    list_display = ('part', 'quantity', 'price')


@admin.register(models.PartInternalPriceBreak)
class PartInternalPriceBreakAdmin(admin.ModelAdmin):
    """Admin class for the PartInternalPriceBreak model."""

    class Meta:
        """Metaclass options."""

        model = models.PartInternalPriceBreak

    list_display = ('part', 'quantity', 'price')

    autocomplete_fields = ('part',)


@admin.register(models.StonePlace)
class StonePlaceAdmin(admin.ModelAdmin):
    """Admin class for the StonePlace model."""

    list_display = ('name', 'description', 'active', 'created_at', 'updated_at')
    search_fields = ('name', 'description')
    list_filter = ('active',)


class CostCardDiamondLineInline(admin.TabularInline):
    """Inline admin for CostCardDiamondLine rows on a CostCard."""

    model = models.CostCardDiamondLine
    extra = 0
    autocomplete_fields = (
        'stone',
        'shape',
        'mm_size',
        'color',
        'cut',
        'quality',
        'setting',
        'stone_place',
    )
    raw_id_fields = ('rate_source',)


class CostCardColorStoneLineInline(admin.TabularInline):
    """Inline admin for CostCardColorStoneLine rows on a CostCard."""

    model = models.CostCardColorStoneLine
    extra = 0
    autocomplete_fields = (
        'stone',
        'shape',
        'mm_size',
        'color',
        'cut',
        'quality',
        'setting',
        'stone_place',
    )
    raw_id_fields = ('rate_source',)


class CostCardFinishLineInline(admin.TabularInline):
    """Inline admin for CostCardFinishLine rows on a CostCard."""

    model = models.CostCardFinishLine
    extra = 0
    autocomplete_fields = ('finish_type',)


@admin.register(models.CostCard)
class CostCardAdmin(admin.ModelAdmin):
    """Admin class for the CostCard model."""

    fields = (
        'revision',
        'name',
        'IPN',
        'keywords',
        'vendor',
        'customer',
        'jewelry_category',
        'sub_category',
        'metal_purity',
        'karat',
        'metal_grams',
        'finding_type',
        'finding_item',
        'finding_price',
        'gross_weight',
        'net_weight',
        'troy_ounce_price',
        'height_mm',
        'height_inch',
        'length_mm',
        'length_inch',
        'width_mm',
        'width_inch',
        'shank_size_mm',
        'shank_size_inch',
        'drape_length_mm',
        'drape_length_inch',
        'design_note',
        'special_note',
        'remarks',
        'image',
        'side_view',
        'back_view',
        'labour_finish_amount',
        'labour_diamond_amount',
        'labour_colorstone_amount',
        'metal_loss_pct',
        'metal_loss_amount',
        'metal_amount',
        'dia_pcs',
        'dia_cts',
        'dia_amount',
        'col_pcs',
        'col_cts',
        'col_amount',
        'stone_pcs',
        'stone_cts',
        'stone_amount',
        'labour_amount',
        'dia_handling_pct',
        'dia_handling_amount',
        'col_handling_pct',
        'col_handling_amount',
        'vendor_markup_pct',
        'vendor_markup_amount',
        'fob',
        'duty_pct',
        'duty_amount',
        'margin_pct',
        'margin_amount',
        'final_amount',
        'notes',
        'revision_of',
        'active',
    )

    list_display = (
        'revision',
        'name',
        'vendor',
        'customer',
        'jewelry_category',
        'sub_category',
        'final_amount',
        'active',
        'created_at',
        'updated_at',
    )

    search_fields = ('revision', 'name', 'IPN', 'keywords')

    autocomplete_fields = (
        'vendor',
        'customer',
        'jewelry_category',
        'sub_category',
        'metal_purity',
        'finding_type',
        'finding_item',
    )

    raw_id_fields = ('revision_of',)

    list_filter = ('active', 'jewelry_category', 'sub_category')

    inlines = [
        CostCardDiamondLineInline,
        CostCardColorStoneLineInline,
        CostCardFinishLineInline,
    ]

    def get_queryset(self, request):
        """Limit the admin to Parts which hold a cost card."""
        return super().get_queryset(request).filter(metal_grams__isnull=False)


@admin.register(models.CostCardDiamondLine)
class CostCardDiamondLineAdmin(admin.ModelAdmin):
    """Admin class for the CostCardDiamondLine model."""

    list_display = (
        'cost_card',
        'stone',
        'shape',
        'pcs',
        'cts',
        'rate',
        'default_rate',
        'amount',
        'active',
        'created_at',
    )
    search_fields = ('cost_card__revision', 'cost_card__name')
    autocomplete_fields = (
        'cost_card',
        'stone',
        'shape',
        'mm_size',
        'color',
        'cut',
        'quality',
        'setting',
        'stone_place',
    )
    raw_id_fields = ('rate_source',)
    list_filter = ('active', 'shape', 'quality')


@admin.register(models.CostCardColorStoneLine)
class CostCardColorStoneLineAdmin(admin.ModelAdmin):
    """Admin class for the CostCardColorStoneLine model."""

    list_display = (
        'cost_card',
        'stone',
        'shape',
        'pcs',
        'cts',
        'rate',
        'default_rate',
        'amount',
        'active',
        'created_at',
    )
    search_fields = ('cost_card__revision', 'cost_card__name')
    autocomplete_fields = (
        'cost_card',
        'stone',
        'shape',
        'mm_size',
        'color',
        'cut',
        'quality',
        'setting',
        'stone_place',
    )
    raw_id_fields = ('rate_source',)
    list_filter = ('active', 'shape', 'quality')


@admin.register(models.CostCardFinishLine)
class CostCardFinishLineAdmin(admin.ModelAdmin):
    """Admin class for the CostCardFinishLine model."""

    list_display = (
        'cost_card',
        'finish_type',
        'rate',
        'active',
        'created_at',
        'updated_at',
    )
    search_fields = ('cost_card__revision', 'finish_type__name')
    autocomplete_fields = ('cost_card', 'finish_type')
    list_filter = ('active', 'finish_type')