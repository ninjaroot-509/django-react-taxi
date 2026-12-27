import React from 'react';
import { render } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import App from './App';

test('guests see the Taxi landing page and both account routes', () => {
  window.localStorage.removeItem('taxi.auth');
  const { container } = render(<MemoryRouter initialEntries={['/']}><App /></MemoryRouter>);
  expect(container.querySelector('h1')).toHaveTextContent('Taxi');
  expect(container.querySelector('a[href="/log-in"]')).toBeInTheDocument();
  expect(container.querySelector('a[href="/sign-up"]')).toBeInTheDocument();
});
