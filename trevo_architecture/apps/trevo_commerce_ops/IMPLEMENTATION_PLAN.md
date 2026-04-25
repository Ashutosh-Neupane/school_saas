# trevo_commerce_ops Implementation Plan

## Done

- target ops boundary defined
- settlement and fulfilment source modules identified
- documentation baseline created

## In Progress

- classify which reports and workspace shortcuts move to ops
- identify which accounting settings belong here versus in payments

## Pending

- create `Trevo Commerce Ops Settings`
- move pick and settlement doctypes into the new app
- move ops reports and dashboards
- add stronger settlement verification tests

## Risks

- courier settlement currently reads shared settings directly
- fulfilment helpers may still rely on payment status fields that should move behind APIs
