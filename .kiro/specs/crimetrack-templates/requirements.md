# Requirements Document

## Introduction

This document specifies the requirements for creating five HTML template files for the CrimeTrack Analytics Corp Django 6.0 application. The templates will provide a dark-themed user interface with Bootstrap 5 styling, Chart.js integration for data visualization, and Spanish language UI elements. The templates must maintain consistency with the existing base template design while implementing specific user interface patterns for date formatting, table display, chart interactivity, and filter layout.

## Glossary

- **Template_System**: The Django 6.0 template rendering engine that processes HTML template files
- **Base_Template**: The existing base.html file located at crimes/templates/crimes/base.html that provides the layout structure
- **Dashboard_Template**: The dashboard.html template file that displays crime statistics and visualizations
- **Crime_List_Template**: The lista_crimenes.html template file that displays a filterable table of crime reports
- **Crime_Detail_Template**: The detalle_crimen.html template file that displays detailed information for a single crime report
- **District_Template**: The distritos.html template file that displays police district information
- **Area_Template**: The areas.html template file that displays community area information
- **Chart_Component**: Interactive Chart.js visualization elements with tooltips, zoom, and animations
- **Filter_Bar**: Fixed filter interface positioned at the top of the page for immediate access
- **Date_Formatter**: Template filter or JavaScript function that formats dates to "15 Ene 2023, 14:30" format
- **Table_Container**: Scrollable table wrapper that displays complete tables with vertical scroll capability

## Requirements

### Requirement 1: Template File Structure

**User Story:** As a Django developer, I want five HTML template files created in the correct directory structure, so that the Template_System can locate and render them properly.

#### Acceptance Criteria

1. THE Template_System SHALL extend the Base_Template using Django template inheritance syntax
2. THE Dashboard_Template SHALL be created at crimes/templates/crimes/dashboard.html
3. THE Crime_List_Template SHALL be created at crimes/templates/crimes/lista_crimenes.html
4. THE Crime_Detail_Template SHALL be created at crimes/templates/crimes/detalle_crimen.html
5. THE District_Template SHALL be created at crimes/templates/crimes/distritos.html
6. THE Area_Template SHALL be created at crimes/templates/crimes/areas.html

### Requirement 2: Dark Theme Consistency

**User Story:** As a user, I want all templates to maintain the existing dark theme design, so that the application has a consistent visual appearance.

#### Acceptance Criteria

1. THE Template_System SHALL use CSS custom properties defined in Base_Template (--ct-dark, --ct-darker, --ct-blue, --ct-cyan, --ct-green, --ct-red, --ct-orange, --ct-card, --ct-border)
2. THE Template_System SHALL apply the ct-card class for card components
3. THE Template_System SHALL apply the ct-table class for table elements
4. THE Template_System SHALL use badge-estado classes for status indicators
5. THE Template_System SHALL use stat-card class for statistic display cards

### Requirement 3: Spanish Language Interface

**User Story:** As a Spanish-speaking user, I want all UI text elements in Spanish, so that I can understand and navigate the application effectively.

#### Acceptance Criteria

1. THE Template_System SHALL render all static text labels in Spanish language
2. THE Template_System SHALL render all button text in Spanish language
3. THE Template_System SHALL render all form labels in Spanish language
4. THE Template_System SHALL render all table headers in Spanish language
5. THE Template_System SHALL render all chart labels in Spanish language
6. THE Template_System SHALL render all error messages in Spanish language

### Requirement 4: Date Format Display

**User Story:** As a user, I want dates displayed in full format with time, so that I can see complete temporal information at a glance.

#### Acceptance Criteria

1. WHEN a datetime value is rendered, THE Date_Formatter SHALL display the date in "DD Mmm YYYY, HH:MM" format
2. THE Date_Formatter SHALL use Spanish month abbreviations (Ene, Feb, Mar, Abr, May, Jun, Jul, Ago, Sep, Oct, Nov, Dic)
3. THE Date_Formatter SHALL use 24-hour time format
4. THE Date_Formatter SHALL apply to all fecha_hora fields in Crime_List_Template
5. THE Date_Formatter SHALL apply to all fecha_hora fields in Crime_Detail_Template

### Requirement 5: Table Display with Vertical Scroll

**User Story:** As a user, I want complete tables with vertical scroll capability, so that I can view all data without pagination interrupting my workflow.

#### Acceptance Criteria

1. THE Table_Container SHALL display complete table structure with thead and tbody elements
2. THE Table_Container SHALL implement vertical scrolling when content exceeds viewport height
3. THE Table_Container SHALL maintain fixed table headers during scroll
4. THE Table_Container SHALL apply to crime list tables in Crime_List_Template
5. THE Table_Container SHALL apply to district tables in District_Template
6. THE Table_Container SHALL apply to area tables in Area_Template

### Requirement 6: Interactive Chart.js Visualizations

**User Story:** As a user, I want interactive charts with tooltips, zoom, and animations, so that I can explore crime data dynamically.

#### Acceptance Criteria

1. THE Chart_Component SHALL initialize Chart.js library version 4.0 or higher
2. WHEN a user hovers over a chart element, THE Chart_Component SHALL display a tooltip with data values
3. THE Chart_Component SHALL enable zoom functionality using mouse wheel or pinch gestures
4. THE Chart_Component SHALL animate chart rendering with smooth transitions
5. THE Chart_Component SHALL apply to crime-by-type charts in Dashboard_Template
6. THE Chart_Component SHALL apply to crime-by-district charts in Dashboard_Template
7. THE Chart_Component SHALL apply to crime-by-year charts in Dashboard_Template
8. THE Chart_Component SHALL use color scheme consistent with dark theme (--ct-blue, --ct-cyan, --ct-green, --ct-red, --ct-orange)

### Requirement 7: Fixed Filter Bar Layout

**User Story:** As a user, I want a fixed filter bar at the top of list pages, so that I can access filtering controls immediately without scrolling.

#### Acceptance Criteria

1. THE Filter_Bar SHALL be positioned at the top of the content area
2. THE Filter_Bar SHALL remain fixed during page scroll
3. THE Filter_Bar SHALL contain form controls for distrito, anio, arrest status, and search query
4. THE Filter_Bar SHALL apply to Crime_List_Template
5. THE Filter_Bar SHALL submit filter parameters via GET request
6. THE Filter_Bar SHALL preserve selected filter values after form submission
7. THE Filter_Bar SHALL use form-control and form-select classes for input styling

### Requirement 8: Bootstrap 5 Integration

**User Story:** As a developer, I want Bootstrap 5 components and utilities used throughout templates, so that the UI is responsive and follows modern design patterns.

#### Acceptance Criteria

1. THE Template_System SHALL use Bootstrap 5 grid system (container, row, col classes)
2. THE Template_System SHALL use Bootstrap 5 utility classes for spacing (m-*, p-*, g-*)
3. THE Template_System SHALL use Bootstrap 5 button classes (btn, btn-primary, btn-secondary)
4. THE Template_System SHALL use Bootstrap 5 form classes (form-control, form-select, form-label)
5. THE Template_System SHALL use Bootstrap 5 card components where applicable
6. THE Template_System SHALL use Bootstrap 5 badge components for status indicators
7. THE Template_System SHALL use Bootstrap 5 pagination component in Crime_List_Template

### Requirement 9: Dashboard Statistics Display

**User Story:** As a user, I want key crime statistics displayed prominently on the dashboard, so that I can quickly assess overall crime trends.

#### Acceptance Criteria

1. THE Dashboard_Template SHALL display total_crimenes value in a stat-card component
2. THE Dashboard_Template SHALL display total_arrestos value in a stat-card component
3. THE Dashboard_Template SHALL display total_domesticos value in a stat-card component
4. THE Dashboard_Template SHALL display pct_arresto value in a stat-card component
5. THE Dashboard_Template SHALL use stat-icon elements with Font Awesome icons
6. THE Dashboard_Template SHALL arrange stat-cards in a responsive grid layout

### Requirement 10: Crime Detail Information Display

**User Story:** As a user, I want comprehensive crime details displayed in an organized layout, so that I can review all available information about a specific crime report.

#### Acceptance Criteria

1. THE Crime_Detail_Template SHALL display case_number field
2. THE Crime_Detail_Template SHALL display fecha_hora field using Date_Formatter
3. THE Crime_Detail_Template SHALL display iucr.primary_type field
4. THE Crime_Detail_Template SHALL display iucr.descripcion field
5. THE Crime_Detail_Template SHALL display ubicacion_tipo.descripcion field
6. THE Crime_Detail_Template SHALL display arrest status as a badge
7. THE Crime_Detail_Template SHALL display domestic status as a badge
8. THE Crime_Detail_Template SHALL display distrito.nombre_distrito field
9. THE Crime_Detail_Template SHALL display community_area.nombre_area field
10. THE Crime_Detail_Template SHALL display direccion.block field
11. THE Crime_Detail_Template SHALL display latitude and longitude coordinates
12. THE Crime_Detail_Template SHALL display estado_caso field
13. THE Crime_Detail_Template SHALL display nivel_prioridad field
14. THE Crime_Detail_Template SHALL organize information into logical sections using ct-card components

### Requirement 11: District List Display

**User Story:** As a user, I want police district information displayed in a table with case counts, so that I can compare district activity levels.

#### Acceptance Criteria

1. THE District_Template SHALL display distrito_id column
2. THE District_Template SHALL display nombre_distrito column
3. THE District_Template SHALL display jefe_distrito column
4. THE District_Template SHALL display telefono column
5. THE District_Template SHALL display zona_ciudad column
6. THE District_Template SHALL display efectivos_asig column
7. THE District_Template SHALL display total_casos column (annotated count)
8. THE District_Template SHALL use ct-table class for table styling
9. THE District_Template SHALL order districts by distrito_id

### Requirement 12: Community Area List Display

**User Story:** As a user, I want community area information displayed with vulnerability indicators, so that I can identify high-risk areas.

#### Acceptance Criteria

1. THE Area_Template SHALL display community_area_id column
2. THE Area_Template SHALL display nombre_area column
3. THE Area_Template SHALL display distrito.nombre_distrito column
4. THE Area_Template SHALL display zona_ciudad column
5. THE Area_Template SHALL display poblacion_est column
6. THE Area_Template SHALL display indice_vulnerab column with badge styling
7. THE Area_Template SHALL display total_casos column (annotated count)
8. THE Area_Template SHALL use ct-table class for table styling
9. THE Area_Template SHALL order areas by indice_vulnerab in descending order
10. WHEN indice_vulnerab is 1, THE Area_Template SHALL apply badge-riesgo-BAJO class
11. WHEN indice_vulnerab is 2, THE Area_Template SHALL apply badge-riesgo-MEDIO class
12. WHEN indice_vulnerab is 3 or 4, THE Area_Template SHALL apply badge-riesgo-ALTO class
13. WHEN indice_vulnerab is 5, THE Area_Template SHALL apply badge-riesgo-MUY_ALTO class

### Requirement 13: Pagination Implementation

**User Story:** As a user, I want pagination controls on the crime list page, so that I can navigate through large datasets efficiently.

#### Acceptance Criteria

1. THE Crime_List_Template SHALL display pagination component at the bottom of the table
2. WHEN there are multiple pages, THE Crime_List_Template SHALL display page numbers
3. WHEN there is a previous page, THE Crime_List_Template SHALL display a "Anterior" link
4. WHEN there is a next page, THE Crime_List_Template SHALL display a "Siguiente" link
5. THE Crime_List_Template SHALL highlight the current page number
6. THE Crime_List_Template SHALL preserve filter parameters in pagination links
7. THE Crime_List_Template SHALL use Bootstrap 5 pagination classes

### Requirement 14: Responsive Layout

**User Story:** As a user, I want templates to adapt to different screen sizes, so that I can use the application on various devices.

#### Acceptance Criteria

1. THE Template_System SHALL use Bootstrap 5 responsive grid classes (col-sm-*, col-md-*, col-lg-*, col-xl-*)
2. WHEN viewport width is less than 768px, THE Template_System SHALL stack stat-cards vertically
3. WHEN viewport width is less than 768px, THE Template_System SHALL enable horizontal scroll for tables
4. THE Template_System SHALL use responsive utility classes (d-none, d-md-block) where appropriate
5. THE Chart_Component SHALL maintain aspect ratio on different screen sizes

### Requirement 15: Chart Configuration

**User Story:** As a developer, I want Chart.js configurations defined in template script blocks, so that charts render with correct data and styling.

#### Acceptance Criteria

1. THE Dashboard_Template SHALL define Chart.js configuration in {% block scripts %}
2. THE Chart_Component SHALL use context data passed from views (crimenes_por_tipo, crimenes_por_distrito, crimenes_por_anio)
3. THE Chart_Component SHALL configure responsive: true option
4. THE Chart_Component SHALL configure maintainAspectRatio: false option
5. THE Chart_Component SHALL configure plugins.legend.display option
6. THE Chart_Component SHALL configure plugins.tooltip.enabled: true option
7. THE Chart_Component SHALL configure plugins.zoom.enabled: true option
8. THE Chart_Component SHALL use dark theme colors for chart elements
9. THE Chart_Component SHALL configure animation.duration between 500 and 1000 milliseconds
