# trevo_commerce_core Implementation Plan

## Done

- target ownership defined
- source modules identified from `denimnation_ecommerce`
- documentation baseline created

## In Progress

- classify current storefront APIs against final app boundaries
- identify settings fields that must leave `Ecommerce Settings`

## Pending

- create `Trevo Commerce Core Settings`
- move core APIs behind new module namespaces
- detach payment callbacks from order placement code
- detach CBMS checks into compliance extension hooks
- replace branding ownership with whitelabel extension points

## Risks

- hidden coupling in checkout and order flows
- current tests may assume the old all-in-one hooks layout
