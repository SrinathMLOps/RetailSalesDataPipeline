-- Create warehouse database
CREATE DATABASE warehouse;

-- Connect to warehouse and create schema
\c warehouse;

CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS marts;
