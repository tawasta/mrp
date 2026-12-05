[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Pre-commit Status](https://github.com/tawasta/mrp/actions/workflows/pre-commit.yml/badge.svg?branch=17.0)](https://github.com/tawasta/mrp/actions/workflows/pre-commit.yml?query=branch%3A17.0)
[![Build Status](https://github.com/tawasta/mrp/actions/workflows/test.yml/badge.svg?branch=17.0)](https://github.com/tawasta/mrp/actions/workflows/test.yml?query=branch%3A17.0)

MRP
====
MRP Addons for Odoo.

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[mgmtsystem_hazard_analysis_fields](mgmtsystem_hazard_analysis_fields/) | 17.0.1.0.0 |  | Work center, location and supplier on the Analysis tab of a hazard
[mgmtsystem_hazard_control_measure_type](mgmtsystem_hazard_control_measure_type/) | 17.0.1.0.0 |  | Type for the control measures of a hazard, with the values defined in the configuration
[mgmtsystem_hazard_residual_risk_default_name](mgmtsystem_hazard_residual_risk_default_name/) | 17.0.1.0.0 |  | Default name of a residual risk evaluation is the name of the hazard
[mgmtsystem_hazard_residual_risk_number](mgmtsystem_hazard_residual_risk_number/) | 17.0.1.0.0 |  | Risk number for residual risk evaluations, and residual risk numbers in the hazard list
[mgmtsystem_hazard_risk_workcenter](mgmtsystem_hazard_risk_workcenter/) | 17.0.1.0.0 |  | Workcenter for Hazard Risk
[mgmtsystem_hazard_test_tree_view](mgmtsystem_hazard_test_tree_view/) | 17.0.1.0.0 |  | Creates a tree view for Implementation Tests of hazard
[mrp_auditlog_rules](mrp_auditlog_rules/) | 17.0.1.1.0 |  | Adds audit log rules for mrp.bom
[mrp_bom_check_recursion_problem](mrp_bom_check_recursion_problem/) | 17.0.1.0.0 |  | Create log records from BoMs that create recursion problems
[mrp_bom_component_menu_allow_create](mrp_bom_component_menu_allow_create/) | 17.0.1.0.0 |  | Allow to Create records in BOM Component Menu to help creating BOMs
[mrp_bom_cost_cron](mrp_bom_cost_cron/) | 17.0.1.0.0 |  | Scheduled action to calculate product's cost price from BoM
[mrp_bom_eco_analysis](mrp_bom_eco_analysis/) | 17.0.1.0.0 |  | ECO analysis modifications
[mrp_bom_emissions](mrp_bom_emissions/) | 17.0.1.0.0 |  | MRP BOM Emissions
[mrp_bom_import_wizard](mrp_bom_import_wizard/) | 17.0.1.0.0 |  | BoM Import (Excel/CSV)
[mrp_bom_lca_excel](mrp_bom_lca_excel/) | 17.0.1.2.2 |  | Export an excel for LCA report of a BoM
[mrp_bom_line_comment](mrp_bom_line_comment/) | 17.0.1.0.0 |  | Allow adding a comment for BoM line
[mrp_bom_line_count](mrp_bom_line_count/) | 17.0.1.0.0 |  | Add a field for BoM line count
[mrp_bom_line_product_tag](mrp_bom_line_product_tag/) | 17.0.1.0.0 |  | Show the component's additional product tags on BoM lines
[mrp_bom_primary_vendor_info](mrp_bom_primary_vendor_info/) | 17.0.1.0.0 |  | Helper fields for showing primary vendor's info
[mrp_bom_raw_material_quantities](mrp_bom_raw_material_quantities/) | 17.0.1.0.0 |  | Helper module for calculating total raw material requirements of a BOM
[mrp_bom_structure_xlsx_cost](mrp_bom_structure_xlsx_cost/) | 17.0.1.0.0 |  | Add cost to MRP BOM Structure XLSX
[mrp_bom_widget_section_and_note_one2many_corrections](mrp_bom_widget_section_and_note_one2many_corrections/) | 17.0.1.0.0 |  | Used to correct how fields are shown in BoM widget module
[mrp_create_purchase_from_work_order](mrp_create_purchase_from_work_order/) | 17.0.2.2.7 |  | Create Purchases from Work Orders
[mrp_inventory_hide_forecasted_inventory](mrp_inventory_hide_forecasted_inventory/) | 17.0.1.0.0 |  | Hide Forecasted Inventory in MRP Inventory tree view
[mrp_inventory_product_category](mrp_inventory_product_category/) | 17.0.1.0.0 |  | Shows product category in mrp.inventory list view
[mrp_inventory_responsible_id](mrp_inventory_responsible_id/) | 17.0.1.0.0 |  | Shows product template responsible id in mrp.inventory list view
[mrp_inventory_sh_product_tags_filter](mrp_inventory_sh_product_tags_filter/) | 17.0.1.0.0 |  | MRP Inventory - Group and Filter by SH product tags
[mrp_inventory_tree_reorder_running_availability](mrp_inventory_tree_reorder_running_availability/) | 17.0.1.0.0 |  | Reorder Running Availability in MRP Inventory tree
[mrp_log_problems](mrp_log_problems/) | 17.0.1.0.0 |  | Module to log MRP related problems
[mrp_multi_level_area_form_group](mrp_multi_level_area_form_group/) | 17.0.1.0.0 |  | Manufacture / User group enables to see MRP Moves
[mrp_multi_level_create_mrp_parameters](mrp_multi_level_create_mrp_parameters/) | 17.0.1.0.0 |  | Module meant for developers to mass create MRP Product Parameters
[mrp_multi_level_move_forecasted_qty](mrp_multi_level_move_forecasted_qty/) | 17.0.1.0.0 |  | Forecasted quantity for mrp.move
[mrp_multi_level_optimization](mrp_multi_level_optimization/) | 17.0.1.0.0 |  | MRP multi level optimization
[mrp_multi_level_queue](mrp_multi_level_queue/) | 17.0.1.0.1 |  | MRP Multi Level with queue jobs
[mrp_multi_level_turnover_report](mrp_multi_level_turnover_report/) | 17.0.1.0.1 |  | Inventory product circulation report
[mrp_operations_disable_sequence_dragging](mrp_operations_disable_sequence_dragging/) | 17.0.1.0.0 |  | Hides sequence column in operations tree view inside BoM
[mrp_product_only_select](mrp_product_only_select/) | 17.0.1.0.0 |  | Disable creating and editing of products from the MO product field
[mrp_production_import_location_quants_to_production](mrp_production_import_location_quants_to_production/) | 17.0.1.0.1 |  | Import products from Stock Location to MO
[mrp_production_import_location_quants_to_production_analytic](mrp_production_import_location_quants_to_production_analytic/) | 17.0.1.0.0 |  | Import products from Stock Location to MO with Analytic Account
[mrp_production_mass_cancel](mrp_production_mass_cancel/) | 17.0.1.0.0 |  | Allow cancellation of production orders en masse
[mrp_production_produce_confirm_message](mrp_production_produce_confirm_message/) | 17.0.1.0.1 |  | First show a confirm message after clicking 'Produce All' button in Manufacturing order
[mrp_production_raw_materials_to_purchase_request](mrp_production_raw_materials_to_purchase_request/) | 17.0.1.0.1 |  | Purchase request creation from manufacturing order
[mrp_production_raw_materials_warning_field](mrp_production_raw_materials_warning_field/) | 17.0.1.0.0 |  | Helper field indicating if materials are available and assigned
[mrp_production_tree_date_planned_start_as_date](mrp_production_tree_date_planned_start_as_date/) | 17.0.1.0.0 |  | Show date planned start as date in mrp production tree
[mrp_production_tree_view_order](mrp_production_tree_view_order/) | 17.0.1.0.1 |  | Order MO tree view by Create Date
[mrp_report_bom_structure_product_unit_price](mrp_report_bom_structure_product_unit_price/) | 17.0.1.0.0 |  | Use product Unit price instead of its multiple on report
[mrp_routing_workcenter_show_sequence](mrp_routing_workcenter_show_sequence/) | 17.0.1.0.0 |  | Show sequence that was visible in 14.0 but has since then been hidden
[mrp_routing_workcenter_translatable_description](mrp_routing_workcenter_translatable_description/) | 17.0.1.0.0 |  | Make Description of MRP Operation translatable
[mrp_subcontracting_compute_as_sudo](mrp_subcontracting_compute_as_sudo/) | 17.0.1.0.0 |  | Process computations as sudo when using MRP Subcontracting
[mrp_unbuild_note_for_mo](mrp_unbuild_note_for_mo/) | 17.0.1.0.0 |  | Unbuild note to Manufacturing order

[//]: # (end addons)
