FROM frappe/erpnext:v16.3.0

USER root
RUN apt-get update && apt-get install -y wget curl procps && rm -rf /var/lib/apt/lists/*

USER frappe
RUN bench get-app hrms --skip-assets

# Copy the custom apps into the container
COPY --chown=frappe:frappe ./denimnation_ecommerce /home/frappe/frappe-bench/apps/denimnation_ecommerce
COPY --chown=frappe:frappe ./nepali_date_bridge /home/frappe/frappe-bench/apps/nepali_date_bridge
COPY --chown=frappe:frappe ./dynamic_qr /home/frappe/frappe-bench/apps/dynamic_qr

RUN /home/frappe/frappe-bench/env/bin/python -m pip install nepali
RUN /home/frappe/frappe-bench/env/bin/python -m pip install -e /home/frappe/frappe-bench/apps/denimnation_ecommerce
RUN /home/frappe/frappe-bench/env/bin/python -m pip install -e /home/frappe/frappe-bench/apps/nepali_date_bridge
RUN /home/frappe/frappe-bench/env/bin/python -m pip install -e /home/frappe/frappe-bench/apps/dynamic_qr
