# ZAP Scanning Report

ZAP by [Checkmarx](https://checkmarx.com/).


## Summary of Alerts

| Risk Level | Number of Alerts |
| --- | --- |
| High | 0 |
| Medium | 0 |
| Low | 0 |
| Informational | 3 |




## Insights

| Level | Reason | Site | Description | Statistic |
| --- | --- | --- | --- | --- |
| Low | Warning |  | ZAP warnings logged - see the zap.log file for details | 156    |
| Info | Informational | http://host.docker.internal:8000 | Percentage of responses with status code 2xx | 3 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of responses with status code 3xx | 12 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of responses with status code 4xx | 86 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with content type application/json | 100 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method DELETE | 16 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method GET | 23 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method OPTIONS | 15 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method PATCH | 14 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method POST | 14 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method PUT | 14 % |
| Info | Informational | http://host.docker.internal:8000 | Count of total endpoints | 419    |
| Info | Informational | http://host.docker.internal:8000 | Percentage of slow responses | 6 % |







## Alerts

| Name | Risk Level | Number of Instances |
| --- | --- | --- |
| A Client Error response code was returned by the server | Informational | 418 |
| Non-Storable Content | Informational | Systemic |
| Storable and Cacheable Content | Informational | 5 |




## Alert Detail



### [ A Client Error response code was returned by the server ](https://www.zaproxy.org/docs/alerts/100000/)



##### Informational (High)

### Description

A response code of 404 was returned by the server.
This may indicate that the application is failing to handle unexpected input correctly.
Raised by the 'Alert on HTTP Response Code Error' script

* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path/
  * Node Name: `http://host.docker.internal:8000/api/auth/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/inventory/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/inventory/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users
  * Node Name: `http://host.docker.internal:8000/api/users`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/
  * Node Name: `http://host.docker.internal:8000/api/users/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path/
  * Node Name: `http://host.docker.internal:8000/api/users/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas
  * Node Name: `http://host.docker.internal:8000/api/v1/areas`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability
  * Node Name: `http://host.docker.internal:8000/api/v1/availability`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs
  * Node Name: `http://host.docker.internal:8000/api/v1/labs`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles
  * Node Name: `http://host.docker.internal:8000/api/v1/roles`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users
  * Node Name: `http://host.docker.internal:8000/api/v1/users`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/computeMetadata/v1/
  * Node Name: `http://host.docker.internal:8000/computeMetadata/v1/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/latest/meta-data/
  * Node Name: `http://host.docker.internal:8000/latest/meta-data/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/metadata/instance
  * Node Name: `http://host.docker.internal:8000/metadata/instance`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/metadata/v1
  * Node Name: `http://host.docker.internal:8000/metadata/v1`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/opc/v1/instance/
  * Node Name: `http://host.docker.internal:8000/opc/v1/instance/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/opc/v2/instance/
  * Node Name: `http://host.docker.internal:8000/opc/v2/instance/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/openstack/latest/meta_data.json
  * Node Name: `http://host.docker.internal:8000/openstack/latest/meta_data.json`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000
  * Node Name: `http://host.docker.internal:8000`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/
  * Node Name: `http://host.docker.internal:8000/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/2731711143291648886
  * Node Name: `http://host.docker.internal:8000/2731711143291648886`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api
  * Node Name: `http://host.docker.internal:8000/api`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/
  * Node Name: `http://host.docker.internal:8000/api/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/5167891892165010863
  * Node Name: `http://host.docker.internal:8000/api/5167891892165010863`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/
  * Node Name: `http://host.docker.internal:8000/api/auth/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/557922920258727882
  * Node Name: `http://host.docker.internal:8000/api/auth/557922920258727882`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/actuator/health
  * Node Name: `http://host.docker.internal:8000/api/auth/actuator/health`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path/
  * Node Name: `http://host.docker.internal:8000/api/auth/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/
  * Node Name: `http://host.docker.internal:8000/api/inventory/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/3702628715506868643
  * Node Name: `http://host.docker.internal:8000/api/inventory/3702628715506868643`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/inventory/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/inventory/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users
  * Node Name: `http://host.docker.internal:8000/api/users`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/
  * Node Name: `http://host.docker.internal:8000/api/users/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/6266492330737512114
  * Node Name: `http://host.docker.internal:8000/api/users/6266492330737512114`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path/
  * Node Name: `http://host.docker.internal:8000/api/users/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1
  * Node Name: `http://host.docker.internal:8000/api/v1`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/
  * Node Name: `http://host.docker.internal:8000/api/v1/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/5275833589163378519
  * Node Name: `http://host.docker.internal:8000/api/v1/5275833589163378519`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/586434100795461377
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/586434100795461377`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/5465138613061773002
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/5465138613061773002`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas
  * Node Name: `http://host.docker.internal:8000/api/v1/areas`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/1019868677855191151
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/1019868677855191151`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability
  * Node Name: `http://host.docker.internal:8000/api/v1/availability`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/854374569164292530
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/854374569164292530`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/8078306410456845160
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/8078306410456845160`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/7439239769699143864
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/7439239769699143864`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/6469662248456627609
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/6469662248456627609`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs
  * Node Name: `http://host.docker.internal:8000/api/v1/labs`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/1856621955508961680
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/1856621955508961680`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/7895790842670386873
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/7895790842670386873`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/7751696437315317842
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/7751696437315317842`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/2196801061716778813
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/2196801061716778813`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles
  * Node Name: `http://host.docker.internal:8000/api/v1/roles`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/5732046715330387655
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/5732046715330387655`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/security/
  * Node Name: `http://host.docker.internal:8000/api/v1/security/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/security/614689045738662969
  * Node Name: `http://host.docker.internal:8000/api/v1/security/614689045738662969`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/security/path
  * Node Name: `http://host.docker.internal:8000/api/v1/security/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/security/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/security/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/8972036432535508535
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/8972036432535508535`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/3009985855719466928
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/3009985855719466928`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users
  * Node Name: `http://host.docker.internal:8000/api/v1/users`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/1910387133470967564
  * Node Name: `http://host.docker.internal:8000/api/v1/users/1910387133470967564`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path/
  * Node Name: `http://host.docker.internal:8000/api/auth/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/inventory/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/inventory/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users
  * Node Name: `http://host.docker.internal:8000/api/users`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/
  * Node Name: `http://host.docker.internal:8000/api/users/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path/
  * Node Name: `http://host.docker.internal:8000/api/users/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas
  * Node Name: `http://host.docker.internal:8000/api/v1/areas`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability
  * Node Name: `http://host.docker.internal:8000/api/v1/availability`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs
  * Node Name: `http://host.docker.internal:8000/api/v1/labs`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles
  * Node Name: `http://host.docker.internal:8000/api/v1/roles`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/security/path
  * Node Name: `http://host.docker.internal:8000/api/v1/security/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/security/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/security/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users
  * Node Name: `http://host.docker.internal:8000/api/v1/users`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path/`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path/
  * Node Name: `http://host.docker.internal:8000/api/auth/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/inventory/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/inventory/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users
  * Node Name: `http://host.docker.internal:8000/api/users`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/
  * Node Name: `http://host.docker.internal:8000/api/users/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path/
  * Node Name: `http://host.docker.internal:8000/api/users/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas
  * Node Name: `http://host.docker.internal:8000/api/v1/areas`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability
  * Node Name: `http://host.docker.internal:8000/api/v1/availability`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs
  * Node Name: `http://host.docker.internal:8000/api/v1/labs`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles
  * Node Name: `http://host.docker.internal:8000/api/v1/roles`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users
  * Node Name: `http://host.docker.internal:8000/api/v1/users`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path/`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path/
  * Node Name: `http://host.docker.internal:8000/api/auth/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/inventory/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/inventory/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users
  * Node Name: `http://host.docker.internal:8000/api/users`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/
  * Node Name: `http://host.docker.internal:8000/api/users/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path/
  * Node Name: `http://host.docker.internal:8000/api/users/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas
  * Node Name: `http://host.docker.internal:8000/api/v1/areas`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability
  * Node Name: `http://host.docker.internal:8000/api/v1/availability`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs
  * Node Name: `http://host.docker.internal:8000/api/v1/labs`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles
  * Node Name: `http://host.docker.internal:8000/api/v1/roles`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users
  * Node Name: `http://host.docker.internal:8000/api/v1/users`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path/
  * Node Name: `http://host.docker.internal:8000/api/auth/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/inventory/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/inventory/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users
  * Node Name: `http://host.docker.internal:8000/api/users`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/
  * Node Name: `http://host.docker.internal:8000/api/users/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path/
  * Node Name: `http://host.docker.internal:8000/api/users/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/analytics/predict/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/analytics/predict/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas
  * Node Name: `http://host.docker.internal:8000/api/v1/areas`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/areas/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/areas/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability
  * Node Name: `http://host.docker.internal:8000/api/v1/availability`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/availability/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/availability/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/inventory/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/inventory/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-blocks/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-blocks/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/lab-schedules/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/lab-schedules/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs
  * Node Name: `http://host.docker.internal:8000/api/v1/labs`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/labs/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/labs/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/notifications/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/notifications/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/penalties/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/penalties/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/reservations/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles
  * Node Name: `http://host.docker.internal:8000/api/v1/roles`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/roles/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/roles/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/supply-reservations/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/supply-reservations/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/tutorial-sessions/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/tutorial-sessions/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users
  * Node Name: `http://host.docker.internal:8000/api/v1/users`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/v1/users/path/
  * Node Name: `http://host.docker.internal:8000/api/v1/users/path/`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``


Instances: 418

### Solution



### Reference



#### CWE Id: [ 388 ](https://cwe.mitre.org/data/definitions/388.html)


#### WASC Id: 20

#### Source ID: 4

### [ Non-Storable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are not storable by caching components such as proxy servers. If the response does not contain sensitive, personal or user-specific information, it may benefit from being stored and cached, to improve performance.

* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `DELETE `
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `OPTIONS`
  * Parameter: ``
  * Attack: ``
  * Evidence: `OPTIONS `
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `PATCH `
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `PUT `
  * Other Info: ``

Instances: Systemic


### Solution

The content may be marked as storable by ensuring that the following conditions are satisfied:
The request method must be understood by the cache and defined as being cacheable ("GET", "HEAD", and "POST" are currently defined as cacheable)
The response status code must be understood by the cache (one of the 1XX, 2XX, 3XX, 4XX, or 5XX response classes are generally understood)
The "no-store" cache directive must not appear in the request or response header fields
For caching by "shared" caches such as "proxy" caches, the "private" response directive must not appear in the response
For caching by "shared" caches such as "proxy" caches, the "Authorization" header field must not appear in the request, unless the response explicitly allows it (using one of the "must-revalidate", "public", or "s-maxage" Cache-Control response directives)
In addition to the conditions above, at least one of the following conditions must also be satisfied by the response:
It must contain an "Expires" header field
It must contain a "max-age" response directive
For "shared" caches such as "proxy" caches, it must contain a "s-maxage" response directive
It must contain a "Cache Control Extension" that allows it to be cached
It must have a status code that is defined as cacheable by default (200, 203, 204, 206, 300, 301, 404, 405, 410, 414, 501).

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3

### [ Storable and Cacheable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are storable by caching components such as proxy servers, and may be retrieved directly from the cache, rather than from the origin server by the caching servers, in response to similar requests from other users. If the response data is sensitive, personal or user-specific, this may result in sensitive information being leaked. In some cases, this may even result in a user gaining complete control of the session of another user, depending on the configuration of the caching components in use in their environment. This is primarily an issue where "shared" caching servers such as "proxy" caches are configured on the local network. This configuration is typically found in corporate or educational environments, for instance.

* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8000/health
  * Node Name: `http://host.docker.internal:8000/health`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8000/openapi.json
  * Node Name: `http://host.docker.internal:8000/openapi.json`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8000/api/auth/path
  * Node Name: `http://host.docker.internal:8000/api/auth/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8000/api/users/path
  * Node Name: `http://host.docker.internal:8000/api/users/path`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`


Instances: 5

### Solution

Validate that the response does not contain sensitive, personal or user-specific information. If it does, consider the use of the following HTTP response headers, to limit, or prevent the content being stored and retrieved from the cache by another user:
Cache-Control: no-cache, no-store, must-revalidate, private
Pragma: no-cache
Expires: 0
This configuration directs both HTTP 1.0 and HTTP 1.1 compliant caching servers to not store the response, and to not retrieve the response (without validation) from the cache, in response to a similar request.

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3


