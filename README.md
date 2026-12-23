# devops-capstone-project

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.9](https://img.shields.io/badge/Python-3.9-green.svg)](https://shields.io/)

![Build Status](https://github.com/Ananthapad77/devops-capstone-project/actions/workflows/ci-build.yaml/badge.svg)
CI runs on every push and pull request.



CI runs on every push and pull request.
## Project Description

**devops-capstone-project** is a customer accounts microservice for an e-commerce website, built as the capstone for the IBM DevOps and Software Engineering Professional Certificate. It is a Python Flask REST API that other microservices can call to manage customer account information (names, emails, addresses and phone numbers).

The service supports these operations:

- **Create** a new account
- **Read** an existing account
- **Update** an account
- **Delete** an account
- **List** all accounts

## Agile Planning

Work for this project is planned with a GitHub Projects Kanban board (New issues, Icebox, Product backlog, Sprint backlog, In progress, Review/QA, Done). User stories are written with the template in `.github/ISSUE_TEMPLATE/user-story.md` and organized into one-week sprints.

## Data Model

| Name         | Type        | Optional |
| ------------ | ----------- | -------- |
| id           | Integer     | False    |
| name         | String(64)  | False    |
| email        | String(64)  | False    |
| address      | String(256) | False    |
| phone_number | String(32)  | True     |
| date_joined  | Date        | False    |

## Project Layout

```
├── service         <- microservice package
│   ├── common/     <- common log and error handlers
│   ├── config.py   <- Flask configuration object
│   ├── models.py   <- code for the persistent model
│   └── routes.py   <- code for the REST API routes
├── setup.cfg       <- tools setup config
└── tests           <- unit tests
```

## Getting Started

```
source bin/setup.sh   # set up the Python 3.9 virtual environment
make install          # install dependencies
make db               # start the Postgres Docker container
```

## License

Licensed under the Apache License. See [LICENSE](LICENSE).
