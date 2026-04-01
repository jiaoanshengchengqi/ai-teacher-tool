// Moment.js configuration
// This file is created to avoid moment import issues
// You can import moment like this: import moment from '../utils/moment';

export default {
  format: (date, format) => {
    // Simple date formatting fallback
    const d = new Date(date);
    if (!format) {
      return d.toLocaleDateString();
    }
    
    const map = {
      'YYYY': d.getFullYear(),
      'MM': String(d.getMonth() + 1).padStart(2, '0'),
      'DD': String(d.getDate()).padStart(2, '0'),
      'HH': String(d.getHours()).padStart(2, '0'),
      'mm': String(d.getMinutes()).padStart(2, '0'),
      'ss': String(d.getSeconds()).padStart(2, '0')
    };
    
    return format.replace(/YYYY|MM|DD|HH|mm|ss/g, matched => map[matched]);
  },
  
  isAfter: (date1, date2) => {
    return new Date(date1) > new Date(date2);
  },
  
  isBefore: (date1, date2) => {
    return new Date(date1) < new Date(date2);
  },
  
  add: (date, amount, unit) => {
    const d = new Date(date);
    switch (unit) {
      case 'days':
        d.setDate(d.getDate() + amount);
        break;
      case 'months':
        d.setMonth(d.getMonth() + amount);
        break;
      case 'years':
        d.setFullYear(d.getFullYear() + amount);
        break;
      default:
        d.setDate(d.getDate() + amount);
    }
    return d;
  },
  
  subtract: (date, amount, unit) => {
    return moment.add(date, -amount, unit);
  },
  
  startOf: (date, unit) => {
    const d = new Date(date);
    switch (unit) {
      case 'day':
        d.setHours(0, 0, 0, 0);
        break;
      case 'month':
        d.setDate(1);
        d.setHours(0, 0, 0, 0);
        break;
      case 'year':
        d.setMonth(0, 1);
        d.setHours(0, 0, 0, 0);
        break;
    }
    return d;
  },
  
  endOf: (date, unit) => {
    const d = new Date(date);
    switch (unit) {
      case 'day':
        d.setHours(23, 59, 59, 999);
        break;
      case 'month':
        d.setMonth(d.getMonth() + 1, 0);
        d.setHours(23, 59, 59, 999);
        break;
      case 'year':
        d.setMonth(11, 31);
        d.setHours(23, 59, 59, 999);
        break;
    }
    return d;
  },
  
  isValid: (date) => {
    return !isNaN(new Date(date).getTime());
  }
};

// Export a simple moment-like object
const moment = {
  format: moment.format,
  isAfter: moment.isAfter,
  isBefore: moment.isBefore,
  add: moment.add,
  subtract: moment.subtract,
  startOf: moment.startOf,
  endOf: moment.endOf,
  isValid: moment.isValid
};

export { moment };