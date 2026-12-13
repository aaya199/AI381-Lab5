import http from 'k6/http';
import { check, sleep } from 'k6';

// Load testing configuration
export const options = {
    stages: [
        { duration: '30s', target: 5 },
        { duration: '1m', target: 10 },
        { duration: '30s', target: 0 },
    ],

    thresholds: {
        http_req_failed: ['rate<0.01'],
        http_req_duration: ['p(95)<300'],
    },
};

// Test execution
export default function () {

    const url = 'http://127.0.0.1/predict';

    const payload = JSON.stringify({
        tenure_months: 120,
        monthly_charges: 1,
        contract: 'month-to-month',
        internet_service: 'dsl',
        support_calls: 50
    });

    const params = {
        headers: {
            'Content-Type': 'application/json',
        },
    };

    const response = http.post(url, payload, params);

    check(response, {
        'Status is 200': (r) => r.status === 200,
        'Response time < 300ms': (r) => r.timings.duration < 300,
    });

    sleep(1);
}