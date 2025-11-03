# Comprehensive Odoo Example Module

## Overview

This module is a **complete educational resource** that demonstrates all available field types, widgets, buttons, ORM methods, and views in Odoo 18. It's designed to be a learning reference for developers implementing custom Odoo modules.

## Module Structure

```
synvio_examples/
├── __manifest__.py                 # Module manifest with metadata
├── __init__.py                     # Python package initializer
├── models/
│   ├── __init__.py
│   └── models.py                   # All data models with extensive comments
├── views/
│   ├── views.xml                   # Main form, list, search views
│   ├── line_and_tag_views.xml      # Child model views
│   └── menu.xml                    # Menu structure and actions
├── security/
│   └── ir.model.access.csv        # Access control rules
└── demo/
    └── demo.xml                    # Sample records for learning
```

## Features Demonstrated

### 1. Field Types (18 different types)

#### Text Fields
- **Char**: Single-line text field
- **Text**: Multi-line text field
- **Html**: Rich HTML editor with formatting

#### Numeric Fields
- **Integer**: Whole numbers
- **Float**: Decimal numbers with configurable precision
- **Monetary**: Currency-aware amounts
- **Percentage**: Float displayed as percentage

#### Boolean Fields
- **Boolean**: Stored as True/False

#### Selection Fields
- **Selection**: Dropdown or radio button choices

#### Date/Time Fields
- **Date**: Date picker
- **Datetime**: Date and time picker
- **Time**: Time duration (stored as float hours)

#### Relational Fields
- **Many2One**: Link to single record (e.g., Company, User)
- **One2Many**: Link to multiple child records (e.g., Record Lines)
- **Many2Many**: Link to multiple records with junction table (e.g., Tags)

#### Special Fields
- **Email**: Email validation
- **URL**: URL validation
- **Image**: Binary image field with preview
- **Binary**: Binary file storage
- **Color**: Integer for color picker

### 2. Widget Types (15+ different widgets)

```xml
<!-- Text widgets -->
<field name="example_description" widget="text" />
<field name="example_html_content" widget="html" />
<field name="example_email" widget="email" />
<field name="example_url" widget="url" />

<!-- Numeric widgets -->
<field name="example_integer" widget="integer" />
<field name="example_float" widget="float" />
<field name="example_monetary" widget="monetary" />
<field name="example_percentage" widget="progressbar" />

<!-- Boolean widgets -->
<field name="example_boolean_checkbox" widget="boolean" />
<field name="example_boolean_toggle" widget="boolean" />

<!-- Selection widgets -->
<field name="example_selection" widget="selection" />
<field name="example_selection_radio" widget="radio" 
    options="{'horizontal': true}" />

<!-- Date/Time widgets -->
<field name="example_date" widget="date" />
<field name="example_datetime" widget="datetime" />
<field name="example_time" widget="float_time" />

<!-- Relational widgets -->
<field name="example_company" widget="many2one" />
<field name="example_lines" widget="one2many" />
<field name="example_tags" widget="many2many_tags" />

<!-- Special widgets -->
<field name="example_color_picker" idget="color-picker"" />
<field name="example_image" widget="image" />
<field name="example_binary_file" widget="binary" />

<!-- Display widgets -->
<field name="state" widget="statusbar" />
<field name="state" widget="badge" />
```

### 3. View Types

#### List View
- Column display with sorting
- Color-coded status badges
- Progress bar indicators
- Inline editing (list/editable)

#### Form View
- Multiple tabs (8 tabs demonstrating different field types)
- Grouped sections
- Status workflow indicator
- Buttons with conditional visibility
- Alerts and notifications
- Chatter for messaging

#### Search View
- Multiple search fields
- Status filters
- Boolean filters
- Date range filters
- Group by options

#### Kanban View
- Card-based display
- Grouped by status
- Progress indicators

#### Pivot/Analytics View
- Data analysis and aggregation
- Row and column dimensions
- Measure calculations

#### Graph/Chart View
- Bar charts
- Data visualization

#### Calendar View
- Date-based display
- Color coding by status

### 4. Button Actions (7 different buttons)

```python
# Workflow state buttons
def action_set_draft(self)              # ↩ Back to Draft
def action_start_progress(self)         # ▶ Start Processing
def action_mark_complete(self)          # ✓ Mark Complete
def action_cancel(self)                 # ✗ Cancel

# Utility buttons
def action_duplicate_record(self)       # 📋 Duplicate Record
def action_toggle_checkbox(self)        # ⚙ Toggle Checkbox
def action_reset_all_fields(self)       # 🔄 Reset Fields
def action_open_related_company(self)   # 🏢 View Company
```

### 5. ORM Features

#### Computed Fields
```python
# Non-stored computed field (calculated on-the-fly)
@api.depends('example_name', 'state')
def _compute_name_format(self):
    for record in self:
        record.example_computed_simple = f"[{record.state}] {record.example_name}"

# Stored computed field (saved in database)
@api.depends('example_float')
def _compute_percentage_of_value(self):
    for record in self:
        record.example_computed_stored = record.example_float * 0.1
```

#### Onchange Methods
```python
@api.onchange('example_selection')
def _onchange_selection_field(self):
    """Update fields when selection changes (without saving)"""
    if self.example_selection == 'option_1':
        self.example_description = 'You selected Option One'

@api.onchange('example_percentage')
def _onchange_percentage_validation(self):
    """Validate input and show warnings"""
    if self.example_percentage < 0 or self.example_percentage > 100:
        return {'warning': {'title': 'Invalid', 'message': 'Must be 0-100'}}
```

#### CRUD Override Methods
```python
def create(self, vals_list):
    """Called when creating records - add custom logic"""
    for vals in vals_list:
        vals['example_name'] = f"[NEW] {vals['example_name']}"
    records = super().create(vals_list)
    for record in records:
        record.message_post(body="Record created!")
    return records

def write(self, vals):
    """Called when updating records - add validation"""
    if 'state' in vals and vals['state'] == 'done':
        for record in self:
            if not record.example_description:
                raise ValueError("Description required!")
    return super().write(vals)

def unlink(self):
    """Called when deleting records - prevent deletion in certain states"""
    for record in self:
        if record.state == 'done':
            raise ValueError("Cannot delete completed records!")
    return super().unlink()
```

### 6. UI Elements

#### Status Workflow
- Visual status indicator with clickable transitions
- State tracking in header

#### Notifications & Alerts
```xml
<!-- Info banner showing conditionally -->
<div class="alert alert-info" role="alert" 
    attrs="{'invisible': [('state', '!=', 'in_progress')]}">
    <strong>In Progress:</strong> This record is being processed.
</div>
```

#### Conditional Display
```xml
<!-- Hide/show buttons based on state -->
<button name="action_start_progress" type="object" 
    string="▶ Start Processing" class="btn btn-secondary"
    attrs="{'invisible': [('state', '!=', 'draft')]}" />
```

#### Color Indicators
```xml
<!-- Badge with color coding -->
<field name="state" widget="badge" 
    decoration-success="state == 'done'" 
    decoration-warning="state == 'in_progress'" 
    decoration-danger="state == 'cancelled'" />
```

## Models Overview

### 1. ExampleRecord (Main Model)
The primary model showcasing all field types and features.

**Key Features:**
- 30+ fields demonstrating every field type
- Computed fields (stored and non-stored)
- Onchange methods with validation
- CRUD overrides (create, write, delete)
- 8 action buttons
- Workflow with 4 states: Draft → In Progress → Done / Cancelled
- Messaging and activity tracking
- Related child records (One2Many)
- Multiple tags (Many2Many)

### 2. ExampleRecordLine (Child Model)
Demonstrates One2Many relationship and hierarchical data.

**Fields:**
- Parent reference
- Sequence (for ordering)
- Description
- Quantity and Unit Price
- Computed Total (qty × price)

### 3. ExampleTag (Reference Model)
Demonstrates Many2Many relationship.

**Fields:**
- Name
- Color indicator

## Demo Data

The module includes 4 sample records demonstrating different scenarios:

1. **Example Product Development** (In Progress)
   - Comprehensive example with all fields populated
   - Multiple line items
   - Tagged with "Important" and "Urgent"

2. **Marketing Campaign Q4 2024** (Draft)
   - Marketing project example
   - Different selection values
   - Tagged for review

3. **Infrastructure Maintenance** (Done)
   - Completed project example
   - Demonstrates "Done" state
   - Tagged as "Completed"

4. **Legacy System Replacement** (Cancelled)
   - Cancelled project example
   - Shows cancelled state handling

## Field Reference

### Text Fields Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_description | Text | text | Multi-line content |
| example_html_content | Html | html | Rich text editor |
| example_readonly_static | Char | char | Non-editable example |
| example_email | Char | email | Email with validation |
| example_url | Char | url | URL with validation |
| tracked_field | Char | char | Tracked in messages |

### Numeric Fields Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_integer | Integer | integer | Whole numbers |
| example_float | Float | float | Decimal numbers |
| example_percentage | Float | float | Percentage (0-100) |
| currency_id | Many2One | many2one | Currency reference |
| example_monetary | Monetary | monetary | Currency-aware amount |
| example_computed_stored | Float | float | Auto-calculated (10% of float) |

### Selection & Boolean Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_selection | Selection | selection | Dropdown choice |
| example_selection_radio | Selection | radio | Radio buttons |
| example_boolean_checkbox | Boolean | boolean | Checkbox |
| example_boolean_toggle | Boolean | boolean | Toggle switch |

### Date & Time Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_date | Date | date | Date picker |
| example_datetime | Datetime | datetime | Date + time picker |
| example_time | Float | float_time | Time duration |

### Relationships Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_company | Many2One | many2one | Company reference |
| example_user | Many2One | many2one | User reference |
| example_lines | One2Many | one2many | Child records |
| example_tags | Many2Many | many2many_tags | Multiple tags |

### Files & Images Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_image | Image | image | Image upload & preview |
| example_binary_file | Binary | binary | File attachment |

### Display & Computed Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_computed_simple | Char | char | Format: [STATE] NAME |
| example_total_lines | Integer | integer | Count of child lines |
| example_copy_field | Char | char | Copied on duplicate |
| example_no_copy_field | Char | char | NOT copied on duplicate |

### Color Picker Tab
| Field | Type | Widget | Purpose |
|-------|------|--------|---------|
| example_color_picker | Integer | color | Color selection |

### Status & Metadata
| Field | Type | Purpose |
|-------|------|---------|
| state | Selection | Workflow status (draft, in_progress, done, cancelled) |
| create_date | Datetime | Auto-set creation time |
| write_date | Datetime | Auto-set update time |
| create_uid | Many2One | Who created it |
| write_uid | Many2One | Who updated it |

## Usage Examples

### Creating a Record
```python
record = env['example.record'].create({
    'example_name': 'My First Example',
    'example_company': env.ref('base.main_company').id,
    'example_integer': 42,
    'example_float': 99.99,
})
```

### Updating a Record
```python
record.write({
    'state': 'in_progress',
    'example_percentage': 50.0,
})
```

### Triggering Button Actions
```python
record.action_mark_complete()  # Change state to Done
record.action_duplicate_record()  # Create a copy
record.action_reset_all_fields()  # Reset to defaults
```

### Working with Related Records
```python
# Add child line items
record.example_lines = [
    (0, 0, {'line_description': 'Task 1', 'line_quantity': 1.0, 'line_unit_price': 100.0}),
    (0, 0, {'line_description': 'Task 2', 'line_quantity': 2.0, 'line_unit_price': 50.0}),
]

# Add tags
record.example_tags = [ref('demo_tag_important'), ref('demo_tag_urgent')]
```

### Searching Records
```python
# Find in progress records
in_progress = env['example.record'].search([('state', '=', 'in_progress')])

# Find records by percentage
high_percentage = env['example.record'].search([('example_percentage', '>', 50)])

# Complex search
complex_search = env['example.record'].search([
    '|',
    ('state', '=', 'done'),
    '&',
    ('example_float', '>', 1000),
    ('example_boolean_checkbox', '=', True),
])
```

## Comments in Code

Every method, field, and complex logic includes clear comments explaining:
- **Purpose**: What the code does
- **Parameters**: What inputs it expects
- **Returns**: What it produces
- **Logic Flow**: How it works
- **Example**: Where applicable

This makes the module ideal for:
✓ Learning Odoo development
✓ Reference implementation
✓ Teaching tool for teams
✓ Base for custom modules

## Installation

1. Copy the module to your `addons` directory
2. Update the Module List (Apps > Update Apps List)
3. Search for "Comprehensive Odoo Example Module"
4. Click Install
5. Go to Examples menu to see the demo records

## Links & Resources

- Model: `example.record`
- Views: List, Form, Search, Kanban, Pivot, Graph, Calendar
- Menu: Examples > Records, Lines, Tags

## License

AGPL-3

## Author

Synvio BV  
https://www.synvio.be
