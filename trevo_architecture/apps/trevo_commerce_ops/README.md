# trevo_commerce_ops

## What This App Does

This app owns the back-office operational layer of commerce.

It owns:
- pick lists
- fulfilment transitions
- sales order flagging
- warehouse-facing reports
- courier settlements
- operational exception handling

## Who Uses It

- warehouse teams
- operations managers
- finance teams reconciling courier settlements

## Key Features

- fulfils only ready-to-process orders
- keeps operational reports separate from storefront APIs
- isolates courier settlement logic from payment-gateway logic

## Setup Checklist

1. install the app
2. configure ops settings and warehouse defaults
3. verify fulfilment workflows
4. verify courier settlement account mappings
5. run fulfilment and settlement tests
