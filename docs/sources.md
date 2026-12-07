# Knowledge-base sources

Inventory of every document the advisor can cite, one table per institution. Generated 2026-12-07 by `python scripts/make_sources_inventory.py` from each file's front matter. Run it again after documents change.

## Rights note

The MIT license in this repository covers the **code**. The documents under `institutions/*/kb/` are copies of public web pages (federal, Illinois state and college sites). They belong to their publishers, and every file records its `source_url`. Check a publisher's terms before redistributing a document outside this project, and never add student records or anything that is not public.

## How to read the tables

- **id** is the file name without `.md`. Citations in answers use this id.
- **layer**: `federal`, `state` or `institution`. A newer document wins when two disagree.
- **retrieved** is the day the page was copied. The Coverage Report lists documents that are getting old.
- **term** is the aid or academic year the page describes, when it states one.

## demo-ccc

25 documents (9 federal, 6 state, 10 institution). Tables: `programs.csv` 30 rows, `deadlines.csv` 22 rows. Folder: `institutions/demo-ccc/`.

| id | title | layer | lang | retrieved | term | source |
|---|---|---|---|---|---|---|
| federal-dependency-status | Dependency Status | federal | en | 2026-10-29 | 2027-28 | [studentaid.gov](https://studentaid.gov/apply-for-aid/fafsa/filling-out/dependency) |
| federal-fafsa-checklist | FAFSA® Checklist: What Students Need | federal | en | 2026-10-29 |  | [studentaid.gov](https://studentaid.gov/articles/things-you-need-for-fafsa/) |
| federal-fafsa-deadlines | 3 FAFSA Deadlines You Need To Know Now | federal | en | 2026-10-28 |  | [studentaid.gov](https://studentaid.gov/articles/3-fafsa-deadlines/) |
| federal-fafsa-parent-steps | Steps for Parents: Filling Out the FAFSA Form | federal | en | 2026-10-28 |  | [studentaid.gov](https://studentaid.gov/articles/fafsa-for-parents/) |
| federal-fafsa-student-steps | Steps for Students: Filling Out the FAFSA Form | federal | en | 2026-10-28 | 2027-28 | [studentaid.gov](https://studentaid.gov/articles/fafsa-student-steps/) |
| federal-fafsa-submission-summary | FAFSA Submission Summary: What You Need To Know | federal | en | 2026-10-29 |  | [studentaid.gov](https://studentaid.gov/articles/fafsa-submission-summary/) |
| federal-financial-aid-glossary | Financial Aid Dictionary: Top Terms Related to Grants, Work-Study, and Student Loans | federal | en | 2026-10-28 |  | [studentaid.gov](https://studentaid.gov/articles/financial-aid-dictionary/) |
| federal-pell-grants | Don’t Miss Out on Federal Pell Grants | federal | en | 2026-10-28 | 2026-27 | [studentaid.gov](https://studentaid.gov/articles/dont-miss-out-on-pell-grants/) |
| federal-work-study | 8 Things You Should Know About Federal Work-Study | federal | en | 2026-10-29 |  | [studentaid.gov](https://studentaid.gov/articles/8-things-federal-work-study/) |
| state-isac-alternative-application | Alternative Application for Illinois Financial Aid | state | en | 2026-10-29 | 2027-28 | [isac.org](https://www.isac.org/students/before-college/financial-aid-planning/retention-of-illinois-rise-act/) |
| state-isac-alternative-application-faqs | Alternative Application for Illinois Financial Aid: General FAQs | state | en | 2026-10-29 | 2027-28 | [isac.org](https://www.isac.org/students/before-college/financial-aid-planning/retention-of-illinois-rise-act/27-28-general-faqs.html) |
| state-isac-map | Monetary Award Program (MAP) | state | en | 2026-10-29 | 2026-27 | [isac.org](https://www.isac.org/students/during-college/types-of-financial-aid/grants/monetary-award-program/) |
| state-isac-non-eligible-noncitizens | Information for Non-Eligible Noncitizens (ISAC) | state | en | 2026-10-29 |  | [isac.org](https://www.isac.org/resources-for-non-us-citizens/) |
| state-isac-priority-access-map | Priority Access for Returning MAP Recipients FAQs | state | en | 2026-10-29 |  | [isac.org](https://www.isac.org/home/priority-access-map-bill) |
| state-isac-student-family-faqs-2026-27 | Student and Family FAQs: The Alternative Application, the RISE Act, and the 2026-27 School Year | state | en | 2026-10-29 | 2026-27 | [isac.org](https://www.isac.org/students/before-college/financial-aid-planning/retention-of-illinois-rise-act/student-family-faqs-2026-27-school-year) |
| institution-ccc-academic-calendar | Academic Calendar 2026-2027 (Credit Programs) | institution | en | 2026-10-29 | 2026-27 | [colleges.ccc.edu](https://colleges.ccc.edu/credit-academic-calendar/) |
| institution-ccc-admissions | Admissions - City Colleges of Chicago | institution | en | 2026-10-29 |  | [ccc.edu](https://www.ccc.edu/departments/admissions/) |
| institution-ccc-apply-financial-aid | Apply for Financial Aid (City Colleges of Chicago) | institution | en | 2026-10-29 |  | [ccc.edu](https://www.ccc.edu/departments/apply/) |
| institution-ccc-food-access-snap | City Colleges' Guide to Food Access and New SNAP Requirements | institution | en | 2026-10-29 | 2025-26 | [events.ccc.edu](https://events.ccc.edu/2025/11/18/city-colleges-guide-to-food-access-and-new-snap-requirements/) |
| institution-ccc-registration | Ready, Set, Register! - City Colleges of Chicago | institution | en | 2026-10-29 |  | [ccc.edu](https://www.ccc.edu/services/registration-process/) |
| institution-ccc-star-scholarship | Chicago Star Scholarship | institution | en | 2026-10-29 |  | [colleges.ccc.edu](https://colleges.ccc.edu/chicago-star-scholarship/) |
| institution-ccc-student-resources | Student Resources: Quick Guide - City Colleges of Chicago | institution | en | 2026-10-29 |  | [ccc.edu](https://www.ccc.edu/menu/student-resources-quick-guide/) |
| institution-ccc-transfer-services | Transfer Services at City Colleges of Chicago | institution | en | 2026-10-29 |  | [pages.ccc.edu](https://pages.ccc.edu/transfer/) |
| institution-ccc-tuition | Tuition - City Colleges of Chicago | institution | en | 2026-10-29 | FY2027 | [ccc.edu](https://www.ccc.edu/departments/tuition-and-fees/) |
| institution-ccc-undocumented-student-services | Undocumented Student Services - City Colleges of Chicago | institution | en | 2026-10-29 |  | [colleges.ccc.edu](https://colleges.ccc.edu/undocumented-student-services/) |

## uic

25 documents (9 federal, 6 state, 10 institution). Tables: `programs.csv` 15 rows, `deadlines.csv` 12 rows. Folder: `institutions/uic/`.

| id | title | layer | lang | retrieved | term | source |
|---|---|---|---|---|---|---|
| federal-dependency-status | Dependency Status | federal | en | 2026-10-29 | 2027-28 | [studentaid.gov](https://studentaid.gov/apply-for-aid/fafsa/filling-out/dependency) |
| federal-fafsa-checklist | FAFSA® Checklist: What Students Need | federal | en | 2026-10-29 |  | [studentaid.gov](https://studentaid.gov/articles/things-you-need-for-fafsa/) |
| federal-fafsa-deadlines | 3 FAFSA Deadlines You Need To Know Now | federal | en | 2026-10-28 |  | [studentaid.gov](https://studentaid.gov/articles/3-fafsa-deadlines/) |
| federal-fafsa-parent-steps | Steps for Parents: Filling Out the FAFSA Form | federal | en | 2026-10-28 |  | [studentaid.gov](https://studentaid.gov/articles/fafsa-for-parents/) |
| federal-fafsa-student-steps | Steps for Students: Filling Out the FAFSA Form | federal | en | 2026-10-28 | 2027-28 | [studentaid.gov](https://studentaid.gov/articles/fafsa-student-steps/) |
| federal-fafsa-submission-summary | FAFSA Submission Summary: What You Need To Know | federal | en | 2026-10-29 |  | [studentaid.gov](https://studentaid.gov/articles/fafsa-submission-summary/) |
| federal-financial-aid-glossary | Financial Aid Dictionary: Top Terms Related to Grants, Work-Study, and Student Loans | federal | en | 2026-10-28 |  | [studentaid.gov](https://studentaid.gov/articles/financial-aid-dictionary/) |
| federal-pell-grants | Don’t Miss Out on Federal Pell Grants | federal | en | 2026-10-28 | 2026-27 | [studentaid.gov](https://studentaid.gov/articles/dont-miss-out-on-pell-grants/) |
| federal-work-study | 8 Things You Should Know About Federal Work-Study | federal | en | 2026-10-29 |  | [studentaid.gov](https://studentaid.gov/articles/8-things-federal-work-study/) |
| state-isac-alternative-application | Alternative Application for Illinois Financial Aid | state | en | 2026-10-29 | 2027-28 | [isac.org](https://www.isac.org/students/before-college/financial-aid-planning/retention-of-illinois-rise-act/) |
| state-isac-alternative-application-faqs | Alternative Application for Illinois Financial Aid: General FAQs | state | en | 2026-10-29 | 2027-28 | [isac.org](https://www.isac.org/students/before-college/financial-aid-planning/retention-of-illinois-rise-act/27-28-general-faqs.html) |
| state-isac-map | Monetary Award Program (MAP) | state | en | 2026-10-29 | 2026-27 | [isac.org](https://www.isac.org/students/during-college/types-of-financial-aid/grants/monetary-award-program/) |
| state-isac-non-eligible-noncitizens | Information for Non-Eligible Noncitizens (ISAC) | state | en | 2026-10-29 |  | [isac.org](https://www.isac.org/resources-for-non-us-citizens/) |
| state-isac-priority-access-map | Priority Access for Returning MAP Recipients FAQs | state | en | 2026-10-29 |  | [isac.org](https://www.isac.org/home/priority-access-map-bill) |
| state-isac-student-family-faqs-2026-27 | Student and Family FAQs: The Alternative Application, the RISE Act, and the 2026-27 School Year | state | en | 2026-10-29 | 2026-27 | [isac.org](https://www.isac.org/students/before-college/financial-aid-planning/retention-of-illinois-rise-act/student-family-faqs-2026-27-school-year) |
| institution-uic-admissions-deadlines | UIC Undergraduate Admissions Deadlines | institution | en | 2026-11-26 | Fall 2027 | [admissions.uic.edu](https://admissions.uic.edu/undergraduate/requirements-deadlines/deadlines) |
| institution-uic-advising | UIC Academic Advising (College of Liberal Arts and Sciences) | institution | en | 2026-11-26 |  | [las.uic.edu](https://las.uic.edu/advising/) |
| institution-uic-apply-financial-aid | UIC Financial Aid: How to Apply | institution | en | 2026-11-26 |  | [financialaid.uic.edu](https://financialaid.uic.edu/aid-process/apply/) |
| institution-uic-child-care | UIC Children's Center (Campus Child Care) | institution | en | 2026-11-26 |  | [littlesparks.uic.edu](https://littlesparks.uic.edu/child-care/campus-child-care-serivces/) |
| institution-uic-counseling-center | UIC Counseling Center | institution | en | 2026-11-26 |  | [counseling.uic.edu](https://counseling.uic.edu/) |
| institution-uic-disability-resource-center | UIC Disability Resource Center | institution | en | 2026-11-26 |  | [drc.uic.edu](https://drc.uic.edu/) |
| institution-uic-food-assistance | UIC Free Food Resources and the Flames Food Pantry | institution | en | 2026-11-26 |  | [wellnesscenter.uic.edu](https://wellnesscenter.uic.edu/resources-and-services/food-assistance/) |
| institution-uic-scholarships | UIC Scholarships | institution | en | 2026-11-26 | Fall 2027 | [financialaid.uic.edu](https://financialaid.uic.edu/types-of-aid/scholarships/) |
| institution-uic-undocumented-resources | UIC DACA and Undocumented Student Resources | institution | en | 2026-11-26 |  | [latinocultural.uic.edu](https://latinocultural.uic.edu/resources/daca-undocumented-resources/) |
| institution-uic-verification | UIC Financial Aid: Verification | institution | en | 2026-11-26 |  | [financialaid.uic.edu](https://financialaid.uic.edu/aid-process/verification/) |

