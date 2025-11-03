# Code Examples & Documentation

## Quick Reference Guide

### Understanding Field Definitions

```python
# BASIC TEXT FIELD
example_name = fields.Char(
    string='Record Name',              # Label shown in UI
    required=True,                     # Must have a value
    help='The main identifier for this example record'  # Tooltip
)

# TEXT AREA (Multi-line)
example_description = fields.Text(
    string='Detailed Description',
    help='Long form text content for detailed information'
)

# HTML RICH TEXT EDITOR
example_html_content = fields.Html(
    string='Rich Text Content',
    help='HTML content with formatting options'
)

# INTEGER (whole numbers only)
example_integer = fields.Integer(
    string='Integer Number',
    default=0,
    help='A whole number without decimals'
)

# FLOAT (decimal numbers)
example_float = fields.Float(
    string='Float Number',
    digits=(12, 2),                    # Total 12 digits, 2 decimal places
    help='A decimal number with 2 decimal places'
)

# MONETARY (currency-aware)
example_monetary = fields.Monetary(
    string='Monetary Amount',
    currency_field='currency_id',     # Reference to currency field
    help='Currency-aware amount'
)

# PERCENTAGE FIELD
example_percentage = fields.Float(
    string='Percentage Value',
    digits=(3, 2),                     # Max 999.99%
    help='Percentage stored as float (e.g., 99.50)'
)

# BOOLEAN (True/False)
example_boolean_checkbox = fields.Boolean(
    string='Enable Feature Checkbox',
    default=False,
    help='Toggle feature on/off with checkbox'
)

# SELECTION (dropdown or radio)
example_selection = fields.Selection(
    selection=[
        ('option_1', 'Option One - Basic Choice'),
        ('option_2', 'Option Two - Another Choice'),
        ('option_3', 'Option Three - Third Choice'),
    ],
    string='Selection Field',
    default='option_1',
    help='Choose one option from predefined list'
)

# DATE FIELD
example_date = fields.Date(
    string='Date Field',
    default=fields.Date.today,         # Current date as default
    help='Select a specific date'
)

# DATE & TIME FIELD
example_datetime = fields.Datetime(
    string='Date and Time',
    default=fields.Datetime.now,       # Current date & time as default
    help='Date with time component'
)

# EMAIL FIELD (with validation)
example_email = fields.Char(
    string='Email Address',
    help='Email field (validated as email)'
)

# URL FIELD (with validation)
example_url = fields.Char(
    string='Website URL',
    help='URL field (validated as URL)'
)

# IMAGE FIELD (binary with preview)
example_image = fields.Image(
    string='Image File',
    help='Binary image field for file uploads'
)

# BINARY FILE FIELD
example_binary_file = fields.Binary(
    string='Document Attachment',
    attachment=True,                   # Store as attachment
    help='Binary file storage'
)

# COLOR PICKER FIELD
example_color_picker = fields.Integer(
    string='Color Picker',
    help='Integer storing color value for color picker widget'
)
```

### Understanding Relational Fields

```python
# MANY2ONE: Link to a single record
example_company = fields.Many2one(
    'res.company',                     # Model to link to
    string='Related Company',
    default=lambda self: self.env.user.company_id,  # Default value
    required=True,
    help='Many2One field - links to single company'
)

# ONE2MANY: Reverse relationship with multiple child records
example_lines = fields.One2many(
    'example.record.line',             # Child model name
    'parent_record_id',                # Field in child model linking back
    string='Related Lines',
    help='One2Many field - multiple child records'
)

# MANY2MANY: Multiple relationships with other records
example_tags = fields.Many2many(
    'example.tag',                     # Target model
    'example_record_tags_rel',         # Junction table name
    'record_id',                       # Field in junction table for this model
    'tag_id',                          # Field in junction table for target model
    string='Tags',
    help='Many2Many field - multiple tags'
)
```

### Understanding Computed Fields

```python
# COMPUTED FIELD (NOT STORED) - Calculated when accessed
# Useful for: Display values, summaries (not needed for reporting)
@api.depends('example_name', 'state')  # Recalculate when these change
def _compute_name_format(self):
    for record in self:
        # Combine name and state: "[DONE] My Record"
        record.example_computed_simple = f"[{record.state.upper()}] {record.example_name}"

# Accessed as: record.example_computed_simple
# NOT saved in database
# Recalculated every time record loads
# Minimal storage overhead


# STORED COMPUTED FIELD - Calculated AND SAVED to database
# Useful for: Reporting, filtering, searching
@api.depends('example_float')          # Recalculate when this changes
def _compute_percentage_of_value(self):
    for record in self:
        if record.example_float:
            # Calculate 10% of the float value
            record.example_computed_stored = record.example_float * 0.1
        else:
            record.example_computed_stored = 0.0

# Field definition
example_computed_stored = fields.Float(
    string='Percentage of Float',
    compute='_compute_percentage_of_value',
    store=True,                        # IMPORTANT: Store in database
    help='Computed field that is stored in database'
)

# When to use:
# - store=False: For display/formatting only
# - store=True: For reporting/filtering/sorting
```

### Understanding Onchange Methods

```python
# ONCHANGE: Triggered when user changes a field (before saving)
# Updates the form view INSTANTLY without saving to database

@api.onchange('example_selection')
def _onchange_selection_field(self):
    """
    When user changes the selection dropdown,
    automatically update the description field
    """
    if self.example_selection == 'option_1':
        self.example_description = 'You selected Option One'
    elif self.example_selection == 'option_2':
        self.example_description = 'You selected Option Two'
    elif self.example_selection == 'option_3':
        self.example_description = 'You selected Option Three'

# Result: Description changes instantly as user selects

# ONCHANGE WITH VALIDATION & WARNING
@api.onchange('example_percentage')
def _onchange_percentage_validation(self):
    """
    Validate percentage is between 0 and 100
    Show warning if invalid
    """
    if self.example_percentage < 0 or self.example_percentage > 100:
        self.example_percentage = 0  # Reset invalid value
        return {
            'warning': {
                'title': 'Invalid Percentage',
                'message': 'Percentage must be between 0 and 100'
            }
        }

# Result: Shows popup warning, resets field

# ONCHANGE WITH DOMAIN (Filter related fields)
@api.onchange('example_company')
def _onchange_company_filter_users(self):
    """Filter users to only show users of selected company"""
    if self.example_company:
        return {
            'domain': {
                'example_user': [('company_id', '=', self.example_company.id)]
            }
        }
```

### Understanding CRUD Override Methods

```python
# CREATE: Called when creating NEW records
def create(self, vals_list):
    """
    Override create() to add custom logic when records are created.
    
    Parameters:
        vals_list: List of dictionaries with field values to create
        
    Returns:
        Created records
    """
    # PRE-CREATE: Modify data before saving
    for vals in vals_list:
        # Example: Add prefix to name
        if 'example_name' in vals:
            vals['example_name'] = f"[NEW] {vals['example_name']}"
    
    # Call parent create
    records = super().create(vals_list)
    
    # POST-CREATE: Actions after saving
    for record in records:
        if record.example_boolean_checkbox:
            # Post message to chatter
            record.message_post(body="Record created with checkbox enabled")
    
    return records


# WRITE: Called when UPDATING records
def write(self, vals):
    """
    Override write() to add custom logic when records are updated.
    
    Parameters:
        vals: Dictionary with fields to update
        
    Returns:
        Boolean indicating success
    """
    # PRE-WRITE: Validation before saving
    if 'state' in vals and vals['state'] == 'done':
        # Require description before marking as done
        for record in self:
            if not record.example_description:
                raise ValueError("Description is required before marking as complete")
    
    # Call parent write
    result = super().write(vals)
    
    # POST-WRITE: Actions after saving
    if 'state' in vals:
        for record in self:
            # Log state change in messages
            record.message_post(body=f"Status changed to {record.state}")
    
    return result


# UNLINK: Called when DELETING records
def unlink(self):
    """
    Override unlink() to prevent deletion in certain states.
    
    Returns:
        Boolean indicating success
    """
    # VALIDATION: Prevent deletion of completed records
    for record in self:
        if record.state == 'done':
            raise ValueError(f"Cannot delete completed record: {record.example_name}")
    
    # Call parent unlink
    return super().unlink()
```

### Understanding Button Actions

```python
# SIMPLE ACTION BUTTON: Change field value
def action_set_draft(self):
    """Button: Set state to Draft"""
    self.state = 'draft'
    self.message_post(body="Record returned to Draft status")


# ACTION WITH VALIDATION: Check before execution
def action_mark_complete(self):
    """Button: Mark record as completed"""
    # Validate required fields
    if not self.example_description:
        raise ValueError("Please add a description before completing")
    
    # Perform action
    self.state = 'done'
    self.message_post(body="Record marked as completed!")


# ACTION THAT CREATES NEW RECORD: Duplicate functionality
def action_duplicate_record(self):
    """Button: Create a duplicate of this record"""
    new_record = self.copy({'example_name': f"{self.example_name} (Copy)"})
    
    # Return action to open new record
    return {
        'type': 'ir.actions.act_window',     # Open window action
        'res_model': 'example.record',        # Model to open
        'res_id': new_record.id,              # Record ID to open
        'view_mode': 'form',                  # Show form view
        'target': 'current',                  # Replace current view
    }


# ACTION THAT OPENS RELATED RECORD: View company
def action_open_related_company(self):
    """Button: Open the related company in a new popup"""
    return {
        'type': 'ir.actions.act_window',
        'res_model': 'res.company',
        'res_id': self.example_company.id,
        'view_mode': 'form',
        'target': 'new',                      # Open in popup dialog
    }


# ACTION THAT TOGGLES BOOLEAN: Toggle checkbox state
def action_toggle_checkbox(self):
    """Button: Toggle the checkbox field"""
    self.example_boolean_checkbox = not self.example_boolean_checkbox
    self.message_post(body=f"Checkbox toggled to: {self.example_boolean_checkbox}")


# ACTION THAT RESETS FIELDS: Clear all values
def action_reset_all_fields(self):
    """Button: Reset all example fields to defaults"""
    self.write({
        'example_integer': 0,
        'example_float': 0.0,
        'example_percentage': 0.0,
        'example_selection': 'option_1',
        'example_boolean_checkbox': False,
        'example_date': fields.Date.today(),
    })
    self.message_post(body="All fields have been reset to defaults")
```

### Understanding Buttons in XML

```xml
<!-- SIMPLE BUTTON: Regular action -->
<button name="action_set_draft" type="object" 
    string="↩ Back to Draft" class="oe_link" />

<!-- BUTTON WITH CONDITION: Only show in certain states -->
<button name="action_start_progress" type="object" 
    string="▶ Start Processing" class="btn btn-secondary"
    attrs="{'invisible': [('state', '!=', 'draft')]}" />
<!-- Shows only when state is 'draft' -->

<!-- BUTTON WITH STYLING: Different button appearance -->
<button name="action_mark_complete" type="object" 
    string="✓ Mark Complete" class="btn btn-success" />

<!-- BUTTON WITH CONFIRMATION: Ask user first -->
<button name="action_cancel" type="object" 
    string="✗ Cancel" class="btn btn-danger"
    confirm="Are you sure you want to cancel?" />

<!-- BUTTON GROUPS: Organize related buttons -->
<footer class="oe_footer">
    <group class="oe_button_group">
        <!-- Workflow buttons -->
        <button name="action_set_draft" type="object" string="↩ Back" />
        <button name="action_mark_complete" type="object" string="✓ Complete" />
        <button name="action_cancel" type="object" string="✗ Cancel" />
    </group>
    <group class="oe_button_group">
        <!-- Utility buttons -->
        <button name="action_duplicate_record" type="object" string="📋 Duplicate" />
        <button name="action_reset_all_fields" type="object" string="🔄 Reset" />
    </group>
</footer>
```

### Understanding Workflow States

```python
# Define state field with workflow
state = fields.Selection(
    selection=[
        ('draft', 'Draft'),           # Initial state
        ('in_progress', 'In Progress'), # Work in progress
        ('done', 'Completed'),         # Finished successfully
        ('cancelled', 'Cancelled'),    # Cancelled/aborted
    ],
    string='Status',
    default='draft',                 # Start in draft
         # Log changes in messages
    help='Workflow state for this record'
)

# Button transitions
def action_set_draft(self):
    self.state = 'draft'           # Draft ← from any state

def action_start_progress(self):
    self.state = 'in_progress'     # Draft → In Progress

def action_mark_complete(self):
    self.state = 'done'            # In Progress → Done

def action_cancel(self):
    self.state = 'cancelled'       # any state → Cancelled

# Workflow diagram:
#
#         ┌─→ in_progress ─┐
#         │                ↓
# draft ──┤            → done
#         │                ↑
#         └─→ cancelled ←──┘
```

### Understanding Copy Behavior

```python
# Fields are COPIED by default on duplicate
example_copy_field = fields.Char(
    string='Field for Copying',
    copy=True,                      # Explicit (default behavior)
    help='This field WILL be copied when duplicating records'
)

# Fields NOT copied on duplicate
example_no_copy_field = fields.Char(
    string='Field NOT Copied',
    copy=False,                     # Prevent copying
    help='This field will NOT be copied when duplicating'
)

# Common fields NOT copied:
# - ID (auto-generated)
# - Create/write dates and users (auto-generated)
# - Many2One foreign keys (often shouldn't copy)
# - Sequence/order fields (often should reset)

# When you call record.copy():
#   - Copied fields: Get the same value
#   - Not copied: Get defaults or are empty
```

### Understanding Tracking

```python
# Track changes to a field in chatter messages
tracked_field = fields.Char(
    string='Tracked Field',
    help='Changes to this field are logged in Messages'
)

# Also track in state field
state = fields.Selection(
    [...],
)

# When tracking=True, Odoo shows:
# ✓ User changed field from "Old Value" to "New Value"
# ✓ Shows in message thread
# ✓ Helps with audit trail

# View the tracked changes in chatter section of form
```

### Understanding Computed Fields with Dependencies

```python
# Single dependency
@api.depends('example_float')
def _compute_percentage_of_value(self):
    """Recalculate whenever example_float changes"""
    for record in self:
        record.example_computed_stored = record.example_float * 0.1

# Multiple dependencies (use multiple @api.depends lines)
@api.depends('example_name')
@api.depends('state')
def _compute_name_format(self):
    """Recalculate when EITHER example_name OR state changes"""
    for record in self:
        record.example_computed_simple = f"[{record.state}] {record.example_name}"

# OR use single line with multiple fields
@api.depends('example_name', 'state')
def _compute_name_format(self):
    """Same as above - recalculate when name or state changes"""
    for record in self:
        record.example_computed_simple = f"[{record.state}] {record.example_name}"

# Nested dependencies through relationships
@api.depends('example_company.name')
def _compute_company_info(self):
    """Recalculate when company or company name changes"""
    for record in self:
        record.company_display = f"Company: {record.example_company.name}"

# Reverse dependencies (One2Many)
@api.depends('example_lines')
def _compute_total_lines(self):
    """Recalculate when child records are added/removed"""
    for record in self:
        record.example_total_lines = len(record.example_lines)
```

## Common Patterns & Best Practices

### Error Handling in Validation

```python
# Method 1: Raise ValueError (stops action)
def action_mark_complete(self):
    if not self.example_description:
        raise ValueError("Description is required!")
    self.state = 'done'

# Method 2: Return warning (user decides)
@api.onchange('example_percentage')
def _onchange_percentage(self):
    if self.example_percentage > 100:
        return {
            'warning': {
                'title': 'Invalid Input',
                'message': 'Percentage cannot exceed 100'
            }
        }

# Method 3: Use _sql_constraints (database level)
_sql_constraints = [
    ('name_unique', 'unique(example_name)', 'Name must be unique!'),
]

# Method 4: Use _constraints (Python level)
@api.constrains('example_float')
def _check_positive_float(self):
    for record in self:
        if record.example_float < 0:
            raise ValueError("Float must be positive!")
```

### Default Values

```python
# Static default
example_integer = fields.Integer(default=0)

# Dynamic default (function)
example_date = fields.Date(default=fields.Date.today)

# Dynamic default (lambda)
example_company = fields.Many2one(
    'res.company',
    default=lambda self: self.env.user.company_id
)

# Dynamic default with parameters
example_user = fields.Many2one(
    'res.users',
    default=lambda self: self.env.user if self.env.user else None
)
```

### Method Chaining

```python
# Odoo methods are chainable
record.write({
    'state': 'done',
    'example_percentage': 100.0,
}).message_post(body="Completed!")

# Same as:
record.write({'state': 'done', 'example_percentage': 100.0})
record.message_post(body="Completed!")
```

## Testing Your Code

### Testing in Console

```python
# Navigate to: Settings → Technical → Console

# Create a record
record = env['example.record'].create({
    'example_name': 'Test Record',
    'example_company': env.ref('base.main_company').id,
    'example_integer': 42,
})

# Test onchange
record._onchange_selection_field()
print(record.example_description)

# Test button
record.action_mark_complete()

# Test computed field
print(record.example_computed_stored)  # Should be 0 (float is 0)

# Test search
records = env['example.record'].search([('state', '=', 'done')])
print(f"Found {len(records)} done records")
```

---

This comprehensive guide covers all the field types, widgets, methods, and patterns used in the Example Module. Refer back to this documentation while building your own custom Odoo modules!
