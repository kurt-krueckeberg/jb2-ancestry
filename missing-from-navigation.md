# Missing from Project's Naviagation

Currently many files and sections of this website and project are not display because
this section of the table of contents in `myst.yml` has been commented out:

```{code} yaml
    - title: Federal Land Records
      children:
        - file: federal-land-records/index.md
          children:
            - file: federal-land-records/federal-land-acquisition.md
            - file: federal-land-records/land-acts.md
            - file: federal-land-records/residency-and-naturalization.md
            - file: federal-land-records/indiana-land-records.md
            - file: federal-land-records/swamplands-act.md
              children:
                - file: federal-land-records/indiana-boondoggle.md
            - file: federal-land-records/viewing-plss.md
            - file: federal-land-records/records-land-and-other.md
            - file: federal-land-records/plats.md
    - title: Bleeke
      children:
        - file: bleeke/bleeke-land-records.md
          title: Bleeke Land Records
    - title: Johann Heinrich Philipp Bleeke
      children:
        - file: bleeke/jhp-bleeke-land-patents.md
        - file: bleeke/jhp-bleeke-1853-school-enumeration.md
    - title: Carl Friedrich Bleeke
      children:
        - file: bleeke/cf-bleeke-bio.md
          title: Biography
        - file: bleeke/carl-friedrich-bleeke-family-us-arrival.md
    - title: Christian Friedrich Bleeke
      children:
        - file: bleeke/cf-bleeke-1853-school-enumeration.md
    - title: Maria Louise Eleonore Bleeke
      children:
        - file: bleeke/maria-louise-eleonore/confirmation.md
    - title: Krückeberg — Carl Friedrich
      children:
        - file: krueckeberg/carl-friedrich-familie-immigration.md
        - file: krueckeberg/1853-school-enumeration.md
        - file: krueckeberg/carl-friedrich-federal-land-records.md
        - file: krueckeberg/carl-friedrich-state-land-records.md
        - file: krueckeberg/carl-friedrich-naturalization.md
        - file: krueckeberg/census.md
    - title: Krückeberg — Karl Heinrich Wilhelm
      children:
        - file: krueckeberg/chw-immigration.md
        - file: krueckeberg/chw_krueckeberg_naturalization_oath_nov_4_1856.md
        - file: krueckeberg/chw_krueckeberg_naturalization_1890.md
    - title: Krückeberg — Johann Heinrich
      children:
        - file: krueckeberg/johann-heinrich/baptism.md
          title: 1806 Baptism
        - file: krueckeberg/johann-heinrich-krueckeberg-naturalization.md
        - file: krueckeberg/1853-school-enumeration-john-henry.md
    - title: Surname
      children:
        - file: surname/krueckeberg-distribution.md
    - title: Background History
      children:
        - file: history/schaumburg-lippe.md
        - file: history/life-in-schaumburg-lippe.md
    - title: Cultural and Legal Background
      children:
        - file: laws/landownership-resources-overview.md
          children:
            - file: laws/laws.md
        - file: hofname/hofname-explained.md
          children:
            - file: hofname/hofname-in-church-registers.md
            - file: hofname/suranems-nonimmutable.md
            - file: hofname/hofname-vs-surname.md
    - title: What Else the Church Register Reveal about Life
      children:
        - file: diseases/disease-and-mortality.md
          children:
            - file: diseases/rote-and-weisse-ruhr.md
            - file: diseases/premature-death-of-young-and-infants.md
        - file: >-
            military/funeral-sermons-for-3-killed-at-the-battle-of-leuthen-petzen.md
        - file: military/battle-of-leuthen.md
```
