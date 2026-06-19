<<<<<<< HEAD
# ERPNext - Customization Fork

> **Note:** This repository is a personal learning/customization fork based on ERPNext.

## Project Overview

ERPNext is a full-featured, open-source ERP system built for modern businesses. This repository serves as a customized branch focused on specific operational enhancements, learning objectives, and custom integrations tailored to specialized workflows. It builds upon the solid foundation of the Frappe framework and ERPNext core modules.

## Key Features

- **Accounting**: Real-time view of cash flow, custom financial reports.
- **HR & Payroll**: Employee lifecycle management, automated payroll processing.
- **Manufacturing**: Multi-level Bill of Materials, shop floor management.
- **Sales & Purchase**: Quote to cash, procure to pay workflows.
- **CRM**: Lead tracking, sales funnel optimization.
- **Projects**: Time tracking, resource allocation.
- **Asset Management**: Asset lifecycle tracking, depreciation.
- **Website & E-commerce**: Integrated storefront and content management.

## Technology Stack

- **Backend**: Python, Frappe Framework, MariaDB / PostgreSQL, Redis, Node.js.
- **Frontend**: JavaScript, Vue.js, HTML5, CSS3/SCSS.
- **Infrastructure**: Docker, Nginx, Supervisor, Redis.

## Installation Instructions

1. **Prerequisites**: Ensure you have Python 3.10+, Node.js 18+, MariaDB 10.6+, and Redis installed.
2. **Install Frappe Bench**:
   ```bash
   pip3 install frappe-bench
   bench init frappe-bench
   ```
3. **Get this repository**:
   ```bash
   cd frappe-bench
   bench get-app erpnext <repository-url>
   ```
4. **Install on a new site**:
   ```bash
   bench new-site site1.local
   bench --site site1.local install-app erpnext
   ```

## Development Setup

1. **Start Development Server**:
   ```bash
   bench start
   ```
2. **Access the application**:
   Open `http://site1.local:8000` in your web browser.
3. **Run Tests**:
   ```bash
   bench --site site1.local run-tests --app erpnext
   ```

## Project Structure

```
erpnext/
├── .github/          # GitHub Actions, workflows, and PR templates
├── docs/             # Documentation source files
├── erpnext/          # Core application code
│   ├── accounts/     # Accounting module
│   ├── crm/          # CRM module
│   ├── hr/           # HR and Payroll modules
│   ├── manufacturing/# Manufacturing module
│   └── ...
├── pyproject.toml    # Python dependencies
├── package.json      # Node.js dependencies
└── README.md         # This file
```

## Documentation Links

- [Official ERPNext Documentation](https://docs.erpnext.com)
- [Frappe Framework Documentation](https://frappeframework.com)
- [Local Development Guide](docs/DEVELOPMENT.md)
- [Architecture Overview](docs/ARCHITECTURE.md)

## FAQ

**Q: Is this the official ERPNext repository?**
A: No, this repository is a personal learning/customization fork based on ERPNext.

**Q: Can I use this for production?**
A: It is primarily intended for learning and custom development. For standard production deployments, it is recommended to use the official release.

## Contribution Guide

While this is a personal fork, suggestions and improvements are welcome!

1. Fork the project.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'feat: add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

Please review our [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for more details.

## License

This project is licensed under the GNU General Public License v3.0 - see the [license.txt](license.txt) file for details.

=======
# erpnext
>>>>>>> ac37213066d8fe2d8c242887c681cf2fe7d5bd52
# ERPNext - Customization Fork

> **Note:** This repository is a personal learning/customization fork based on ERPNext.
