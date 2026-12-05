import os
import mysql.connector
from mysql.connector import Error

FILTER_COLUMNS = {'make': 'make', 'model': 'model', 'location': 'location',
                  'min_price': 'price_etb', 'max_price': 'price_etb',
                  'min_year': 'year', 'max_year': 'year'}


def _connect():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST', '127.0.0.1'), port=int(os.getenv('DB_PORT', '3306')),
        database=os.getenv('DB_NAME', 'ecar_intel'), user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''), connection_timeout=4)


def get_vehicles(filters=None):
    '''Read vehicle records using allow-listed SQL fragments and bound values.'''
    filters = filters or {}
    clauses, params = [], []
    for key in ('make', 'model', 'location'):
        value = filters.get(key)
        if value:
            clauses.append(FILTER_COLUMNS[key] + ' LIKE %s')
            params.append('%' + value + '%')
    for key, operator in (('min_price', '>='), ('max_price', '<='), ('min_year', '>='), ('max_year', '<=')):
        value = filters.get(key)
        if value not in (None, ''):
            try:
                params.append(float(value) if 'price' in key else int(value))
            except (TypeError, ValueError):
                continue
            clauses.append(FILTER_COLUMNS[key] + ' ' + operator + ' %s')
    ids = filters.get('ids')
    if ids:
        ids = [int(item) for item in ids[:4]]
        clauses.append('vehicle_id IN (' + ','.join(['%s'] * len(ids)) + ')')
        params.extend(ids)
    sql = ('SELECT vehicle_id, source_name, source_url, make, model, year, price_etb, '
           'mileage_km, fuel_type, transmission, condition_label, location, listing_completeness '
           'FROM vehicles')
    if clauses:
        sql += ' WHERE ' + ' AND '.join(clauses)
    sql += ' ORDER BY collected_at DESC LIMIT 100'
    try:
        connection = _connect()
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, tuple(params))
            rows = cursor.fetchall()
            cursor.close()
            return rows, None
        finally:
            connection.close()
    except (Error, OSError, ValueError) as exc:
        return [], 'Database is not ready or unavailable: ' + str(exc)


def get_vehicle_by_id(vehicle_id):
    try:
        connection = _connect()
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute('SELECT * FROM vehicles WHERE vehicle_id = %s', (vehicle_id,))
            row = cursor.fetchone()
            cursor.close()
            return row, None
        finally:
            connection.close()
    except (Error, OSError, ValueError) as exc:
        return None, 'Database is not ready or unavailable: ' + str(exc)
