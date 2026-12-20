import os

PKG = "in.alhilal.auqatenamaz"
JAVA_DIR = "android/app/src/main/java/in/alhilal/auqatenamaz"
RES = "android/app/src/main/res"

os.makedirs(JAVA_DIR, exist_ok=True)
os.makedirs(RES + "/layout", exist_ok=True)
os.makedirs(RES + "/xml", exist_ok=True)
os.makedirs(RES + "/drawable", exist_ok=True)

java = '''package in.alhilal.auqatenamaz;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.widget.RemoteViews;

import java.util.Calendar;
import java.util.TimeZone;

public class PrayerWidget extends AppWidgetProvider {
    private static final String[] NAMES = {"فجر", "ظہر", "عصر", "مغرب", "عشاء"};
    private static final int[] TIMES = {6 * 60 + 40, 14 * 60, 16 * 60 + 15, 17 * 60 + 35, 19 * 60 + 45};
    private static final String[] LABELS = {"6:40 AM", "2:00 PM", "4:15 PM", "5:35 PM", "7:45 PM"};
    private static final int[] NAME_IDS = {R.id.w_n0, R.id.w_n1, R.id.w_n2, R.id.w_n3, R.id.w_n4};
    private static final int[] TIME_IDS = {R.id.w_t0, R.id.w_t1, R.id.w_t2, R.id.w_t3, R.id.w_t4};
    private static final int[] REM_IDS = {R.id.w_r0, R.id.w_r1, R.id.w_r2, R.id.w_r3, R.id.w_r4};
    private static final int[] STRIP_IDS = {R.id.w_s0, R.id.w_s1, R.id.w_s2, R.id.w_s3, R.id.w_s4};
    private static final String[] REMINDERS = {"6:30 • 6:35", "1:50 • 1:55", "4:05 • 4:10", "5:25 • 5:30", "7:35 • 7:40"};

    @Override
    public void onUpdate(Context context, AppWidgetManager manager, int[] ids) {
        for (int id : ids) {
            RemoteViews views = new RemoteViews(context.getPackageName(), R.layout.widget_prayer);

            Calendar cal = Calendar.getInstance(TimeZone.getTimeZone("Asia/Kolkata"));
            int now = cal.get(Calendar.HOUR_OF_DAY) * 60 + cal.get(Calendar.MINUTE);
            int nextIdx = 0;
            int remain = TIMES[0] + 1440 - now;
            for (int i = 0; i < TIMES.length; i++) {
                if (TIMES[i] > now) { nextIdx = i; remain = TIMES[i] - now; break; }
            }
            int prev = nextIdx == 0 ? TIMES[TIMES.length - 1] - 1440 : TIMES[nextIdx - 1];
            int next = TIMES[nextIdx] + (nextIdx == 0 && now >= TIMES[TIMES.length - 1] ? 1440 : 0);
            int pct = (int) Math.max(0, Math.min(100, (now - prev) * 100.0 / (next - prev)));
            views.setProgressBar(R.id.w_progress, 100, pct, false);
            int rh = remain / 60, rm = remain % 60;
            String remainText = rh > 0 ? "\u2067" + rh + " گھنٹے " + rm + " منٹ\u2069" : "\u2067" + rm + " منٹ\u2069";
            views.setTextViewText(R.id.w_next, "اگلی نماز: " + NAMES[nextIdx] + " — باقی " + remainText);

            for (int i = 0; i < NAMES.length; i++) {
                views.setTextViewText(NAME_IDS[i], NAMES[i]);
                views.setTextViewText(TIME_IDS[i], LABELS[i]);
                views.setTextViewText(REM_IDS[i], REMINDERS[i]);
                views.setInt(STRIP_IDS[i], "setBackgroundResource",
                        i == nextIdx ? R.drawable.strip_bg_active : R.drawable.strip_bg);
            }

            Intent intent = new Intent(context, MainActivity.class);
            PendingIntent pending = PendingIntent.getActivity(
                    context, 0, intent,
                    PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
            views.setOnClickPendingIntent(R.id.w_root, pending);

            manager.updateAppWidget(id, views);
        }
    }
}
'''

def strip(i):
    return (
        '    <LinearLayout android:id="@+id/w_s%d" android:layout_width="match_parent" '
        'android:layout_height="0dp" android:layout_weight="1" android:layout_marginTop="6dp" '
        'android:background="@drawable/strip_bg" android:gravity="center_vertical" '
        'android:orientation="horizontal" android:paddingLeft="14dp" android:paddingRight="14dp">\n'
        '        <LinearLayout android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:orientation="vertical">\n'
        '            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="یاددہانی" android:textColor="#F3D97B" android:textSize="11sp" />\n'
        '            <TextView android:id="@+id/w_r%d" android:layout_width="wrap_content" android:layout_height="wrap_content" android:textColor="#D8EFE4" android:textSize="13sp" />\n'
        '        </LinearLayout>\n'
        '        <TextView android:id="@+id/w_t%d" android:layout_width="0dp" android:layout_height="wrap_content" '
        'android:layout_weight="1" android:gravity="center" android:textColor="#FFFFFF" android:textSize="24sp" android:textStyle="bold" />\n'
        '        <TextView android:id="@+id/w_n%d" android:layout_width="0dp" android:layout_height="wrap_content" '
        'android:layout_weight="1" android:gravity="right" android:textColor="#FFFFFF" android:textSize="22sp" android:textStyle="bold" />\n'
        '    </LinearLayout>' % (i, i, i, i)
    )

rows = "\n".join(strip(i) for i in range(5))

layout = '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/w_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/widget_bg"
    android:gravity="center_horizontal"
    android:orientation="vertical"
    android:padding="14dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="اوقاتِ نماز کا چارٹ"
        android:textColor="#F3D97B"
        android:textSize="22sp"
        android:textStyle="bold" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="مسجد حاجی میؤ خاں | جامعہ صدیقیہ عین العلوم"
        android:textColor="#D8EFE4"
        android:textSize="13sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="ہوڈل روڈ، نوح میوات، ہریانہ، الہند"
        android:textColor="#D8EFE4"
        android:textSize="12sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="یاددہانی: ہر نماز سے 10 و 5 منٹ پہلے"
        android:textColor="#F3D97B"
        android:textSize="12sp" />

    <TextView
        android:id="@+id/w_next"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:paddingTop="6dp"
        android:paddingBottom="6dp"
        android:textColor="#F3D97B"
        android:textSize="14sp" />

    <ProgressBar
        android:id="@+id/w_progress"
        style="?android:attr/progressBarStyleHorizontal"
        android:layout_width="match_parent"
        android:layout_height="6dp"
        android:max="100"
        android:progress="0"
        android:progressDrawable="@drawable/widget_progress" />

''' + rows + '''

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:paddingTop="6dp"
        android:text="آخری اپڈیٹ: 20 دسمبر 2026  •  محمد ذاکر ساحل"
        android:textColor="#F3D97B"
        android:textSize="13sp" />
</LinearLayout>
'''

info = '''<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="250dp"
    android:minHeight="220dp"
    android:targetCellWidth="4"
    android:targetCellHeight="3"
    android:updatePeriodMillis="1800000"
    android:initialLayout="@layout/widget_prayer"
    android:resizeMode="horizontal|vertical"
    android:widgetCategory="home_screen"
    android:description="@string/app_name" />
'''

bg = '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <corners android:radius="22dp" />
    <solid android:color="#06392B" />
    <stroke android:width="2dp" android:color="#C9A227" />
</shape>
'''

with open(JAVA_DIR + "/PrayerWidget.java", "w") as f:
    f.write(java)
with open(RES + "/layout/widget_prayer.xml", "w") as f:
    f.write(layout)
with open(RES + "/xml/widget_prayer_info.xml", "w") as f:
    f.write(info)
with open(RES + "/drawable/widget_bg.xml", "w") as f:
    f.write(bg)

strip_bg = """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <corners android:radius="14dp" />
    <solid android:color="#1AFFFFFF" />
    <stroke android:width="1dp" android:color="#59F3D97B" />
</shape>
"""
strip_bg_active = strip_bg.replace("#1AFFFFFF", "#47C9A227").replace("#59F3D97B", "#F3D97B")
progress = """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@android:id/background">
        <shape android:shape="rectangle">
            <corners android:radius="99dp" />
            <solid android:color="#38FFFFFF" />
        </shape>
    </item>
    <item android:id="@android:id/progress">
        <clip>
            <shape android:shape="rectangle">
                <corners android:radius="99dp" />
                <solid android:color="#F3D97B" />
            </shape>
        </clip>
    </item>
</layer-list>
"""
with open(RES + "/drawable/strip_bg.xml", "w") as f:
    f.write(strip_bg)
with open(RES + "/drawable/strip_bg_active.xml", "w") as f:
    f.write(strip_bg_active)
with open(RES + "/drawable/widget_progress.xml", "w") as f:
    f.write(progress)

manifest_path = "android/app/src/main/AndroidManifest.xml"
with open(manifest_path) as f:
    manifest = f.read()

receiver = '''
        <receiver
            android:name=".PrayerWidget"
            android:exported="true"
            android:label="اوقاتِ نماز">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
            </intent-filter>
            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/widget_prayer_info" />
        </receiver>
'''
if "PrayerWidget" not in manifest:
    manifest = manifest.replace("</application>", receiver + "    </application>")
    with open(manifest_path, "w") as f:
        f.write(manifest)

print("widget added")
