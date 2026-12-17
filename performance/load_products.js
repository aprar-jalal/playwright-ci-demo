import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 5,          // 5 virtual users at the same time
  duration: '20s', // for 20 seconds
   thresholds: {
    http_req_duration: ['p(95)<500'],  // 95% of requests under 500 ms
    http_req_failed:   ['rate<0.01'],  // less than 1% errors
    checks:            ['rate>0.99'],  // more than 99% of checks pass
}};

export default function () {
  const res = http.get('https://api.practicesoftwaretesting.com/products');
  check(res, {
    'status is 200': (r) => r.status === 200,
  });
  sleep(1); // each user waits 1 second between requests
}