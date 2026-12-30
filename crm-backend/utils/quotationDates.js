const revisionDateFormat = new Intl.DateTimeFormat('en-US', {
  timeZone: 'Asia/Kolkata',
  year: 'numeric',
  month: '2-digit',
  day: '2-digit',
});

const formatQuotationRevisionDate = (lastRevisedAt) => {
  if (!lastRevisedAt) return '';
  const date = new Date(lastRevisedAt);
  if (Number.isNaN(date.getTime())) return '';

  const { year, month, day } = Object.fromEntries(
    revisionDateFormat.formatToParts(date).map(({ type, value }) => [type, value]),
  );
  return `${year}-${month}-${day}`;
};

module.exports = { formatQuotationRevisionDate };
